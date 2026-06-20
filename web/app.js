/* app.js
 * Client-side mirror of src/avatar_generator/*.py so the demo runs with
 * no backend. Keep the logic in sync if you change the Python version —
 * this is intentionally a straight port, not a reimplementation.
 */

const ATTRIBUTES = {
  skin_tone: ["#FFE0BD", "#F1C27D", "#E0AC69", "#C68642", "#8D5524", "#5C3317"],
  face_shape: ["oval", "round", "square", "heart", "long"],
  hair_type: ["straight", "wavy", "curly", "coily", "shaved", "bald"],
  hair_style: ["short", "medium", "long", "updo", "buzz"],
  body_type: ["slim", "average", "broad", "curvy", "stocky"],
  outfit: ["tshirt", "hoodie", "blazer", "dress", "tank_top"],
  accessory: ["none", "glasses", "earrings", "hat", "headphones"],
};

const FACE_SHAPE_RX = {
  oval: [55, 65], round: [60, 60], square: [58, 58], heart: [56, 64], long: [50, 70],
};

const HAIR_PATHS = {
  straight: c => `<path d="M40,60 Q100,10 160,60 L160,90 Q100,40 40,90 Z" fill="${c}"/>`,
  wavy: c => `<path d="M35,65 Q60,30 100,40 Q140,30 165,65 L160,100 Q100,60 40,100 Z" fill="${c}"/>`,
  curly: c => `<circle cx="55" cy="55" r="20" fill="${c}"/><circle cx="100" cy="40" r="22" fill="${c}"/><circle cx="145" cy="55" r="20" fill="${c}"/>`,
  coily: c => `<circle cx="50" cy="50" r="16" fill="${c}"/><circle cx="80" cy="35" r="18" fill="${c}"/><circle cx="120" cy="35" r="18" fill="${c}"/><circle cx="150" cy="50" r="16" fill="${c}"/>`,
  shaved: c => `<path d="M45,65 Q100,35 155,65 L155,75 Q100,50 45,75 Z" fill="${c}" opacity="0.5"/>`,
  bald: () => "",
};

const OUTFIT_SHAPES = {
  tshirt: c => `<path d="M60,180 L60,140 L80,125 L120,125 L140,140 L140,180 Z" fill="${c}"/>`,
  hoodie: c => `<path d="M55,185 L55,135 L75,118 L100,128 L125,118 L145,135 L145,185 Z" fill="${c}"/>`,
  blazer: c => `<path d="M58,182 L58,138 L82,122 L100,132 L118,122 L142,138 L142,182 Z" fill="${c}"/><line x1="100" y1="132" x2="100" y2="182" stroke="black" stroke-opacity="0.15"/>`,
  dress: c => `<path d="M65,182 L60,135 L80,122 L120,122 L140,135 L135,182 Z" fill="${c}"/>`,
  tank_top: c => `<path d="M68,180 L68,140 L85,130 L115,130 L132,140 L132,180 Z" fill="${c}"/>`,
};

const ACCESSORY_SHAPES = {
  none: () => "",
  glasses: () => `<circle cx="82" cy="100" r="12" fill="none" stroke="#222" stroke-width="3"/><circle cx="118" cy="100" r="12" fill="none" stroke="#222" stroke-width="3"/><line x1="94" y1="100" x2="106" y2="100" stroke="#222" stroke-width="3"/>`,
  earrings: a => `<circle cx="62" cy="118" r="3" fill="${a}"/><circle cx="138" cy="118" r="3" fill="${a}"/>`,
  hat: a => `<path d="M45,55 Q100,15 155,55 L155,62 L45,62 Z" fill="${a}"/>`,
  headphones: a => `<path d="M55,70 Q100,30 145,70" fill="none" stroke="${a}" stroke-width="5"/><rect x="48" y="68" width="14" height="20" rx="4" fill="${a}"/><rect x="138" y="68" width="14" height="20" rx="4" fill="${a}"/>`,
};

// ---------- helpers ----------
function choice(arr, rng = Math.random) { return arr[Math.floor(rng() * arr.length)]; }

function randomAttributes() {
  const a = {};
  for (const [k, v] of Object.entries(ATTRIBUTES)) a[k] = choice(v);
  return a;
}

function hslToHex(h, s, l) {
  // h, s, l in [0,1]
  const a = s * Math.min(l, 1 - l);
  const f = n => {
    const k = (n + h * 12) % 12;
    const color = l - a * Math.max(Math.min(k - 3, 9 - k, 1), -1);
    return Math.round(255 * color).toString(16).padStart(2, "0");
  };
  return `#${f(0)}${f(8)}${f(4)}`.toUpperCase();
}

const SCHEMES = ["complementary", "analogous", "triadic", "split_complementary"];

function hueOffsets(scheme) {
  if (scheme === "complementary") return [0.5, 0.5 + (Math.random() * 0.1 - 0.05)];
  if (scheme === "analogous") return [1 / 12, 2 / 12];
  if (scheme === "triadic") return [1 / 3, 2 / 3];
  if (scheme === "split_complementary") return [0.5 - 1 / 12, 0.5 + 1 / 12];
}

function generatePalette() {
  const baseHue = Math.random();
  const scheme = choice(SCHEMES);
  const [off2, off3] = hueOffsets(scheme);
  const sat = 0.45 + Math.random() * 0.3;
  const lightMain = 0.40 + Math.random() * 0.15;
  const lightAccent = 0.55 + Math.random() * 0.15;

  const hue2 = (baseHue + off2) % 1.0;
  const hue3 = (baseHue + off3) % 1.0;

  return {
    hair_color: hslToHex(baseHue, sat, lightMain),
    outfit_color: hslToHex(hue2, sat, lightMain),
    accent_color: hslToHex(hue3, sat * 0.8, lightAccent),
    _scheme: scheme,
  };
}

function generateRandomBaselinePalette() {
  const randHex = () => "#" + Array.from({ length: 3 }, () =>
    Math.floor(Math.random() * 256).toString(16).padStart(2, "0")).join("").toUpperCase();
  return { hair_color: randHex(), outfit_color: randHex(), accent_color: randHex(), _scheme: "random_baseline" };
}

function renderAvatarSVG(attrs, palette) {
  const [rx, ry] = FACE_SHAPE_RX[attrs.face_shape] || [58, 62];
  const skin = attrs.skin_tone;
  const hairSvg = (HAIR_PATHS[attrs.hair_type] || (() => ""))(palette.hair_color);
  const outfitSvg = (OUTFIT_SHAPES[attrs.outfit] || (() => ""))(palette.outfit_color);
  const accessorySvg = (ACCESSORY_SHAPES[attrs.accessory] || (() => ""))(palette.accent_color);

  return `<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
    <rect width="200" height="200" fill="#F4F1EA"/>
    ${outfitSvg}
    <ellipse cx="100" cy="95" rx="${rx}" ry="${ry}" fill="${skin}"/>
    ${hairSvg}
    <circle cx="82" cy="95" r="4" fill="#222"/>
    <circle cx="118" cy="95" r="4" fill="#222"/>
    <path d="M90,115 Q100,122 110,115" fill="none" stroke="#222" stroke-width="2"/>
    ${accessorySvg}
  </svg>`;
}

// ---------- diversity sampler ----------
function uniformRandomBatch(n) {
  return Array.from({ length: n }, randomAttributes);
}

function stratifiedDiverseBatch(n) {
  const queues = {};
  for (const [attr, values] of Object.entries(ATTRIBUTES)) {
    const reps = Math.ceil(n / values.length);
    let cycle = [];
    for (let i = 0; i < reps; i++) {
      const shuffled = [...values].sort(() => Math.random() - 0.5);
      cycle = cycle.concat(shuffled);
    }
    queues[attr] = cycle.slice(0, n);
  }
  const batch = [];
  for (let i = 0; i < n; i++) {
    const avatar = {};
    for (const attr of Object.keys(ATTRIBUTES)) avatar[attr] = queues[attr][i];
    batch.push(avatar);
  }
  return batch.sort(() => Math.random() - 0.5);
}

function normalizedEntropy(values, possibleCount) {
  if (!values.length) return 0;
  const counts = {};
  for (const v of values) counts[v] = (counts[v] || 0) + 1;
  const total = values.length;
  let entropy = 0;
  for (const c of Object.values(counts)) {
    const p = c / total;
    entropy -= p * Math.log2(p);
  }
  const maxEntropy = possibleCount > 1 ? Math.log2(possibleCount) : 1;
  return maxEntropy > 0 ? entropy / maxEntropy : 0;
}

function batchDiversityReport(batch) {
  const report = {};
  for (const attr of Object.keys(ATTRIBUTES)) {
    const values = batch.map(a => a[attr]);
    report[attr] = normalizedEntropy(values, ATTRIBUTES[attr].length);
  }
  const avg = Object.values(report).reduce((a, b) => a + b, 0) / Object.keys(report).length;
  report._average = avg;
  return report;
}

// ---------- UI wiring ----------
let currentMode = "harmony";
let currentAttrs = randomAttributes();

function renderCurrent() {
  const palette = currentMode === "harmony" ? generatePalette() : generateRandomBaselinePalette();
  const svg = renderAvatarSVG(currentAttrs, palette);
  document.getElementById("avatar-frame").innerHTML = svg;

  const meta = document.getElementById("avatar-meta");
  meta.innerHTML = "";
  const addRow = (label, value, isColor = false) => {
    const dt = document.createElement("dt");
    dt.textContent = label;
    const dd = document.createElement("dd");
    if (isColor) {
      dd.innerHTML = `<span class="swatch" style="background:${value}"></span>${value}`;
    } else {
      dd.textContent = value;
    }
    meta.appendChild(dt);
    meta.appendChild(dd);
  };
  addRow("scheme", palette._scheme);
  addRow("hair", palette.hair_color, true);
  addRow("outfit", palette.outfit_color, true);
  addRow("accent", palette.accent_color, true);
  addRow("face", currentAttrs.face_shape);
  addRow("body", currentAttrs.body_type);
}

document.getElementById("regenerate").addEventListener("click", () => {
  currentAttrs = randomAttributes();
  renderCurrent();
});

document.getElementById("mode-harmony").addEventListener("click", (e) => {
  currentMode = "harmony";
  document.querySelectorAll(".mode-btn").forEach(b => b.classList.remove("active"));
  e.target.classList.add("active");
  renderCurrent();
});

document.getElementById("mode-random").addEventListener("click", (e) => {
  currentMode = "random";
  document.querySelectorAll(".mode-btn").forEach(b => b.classList.remove("active"));
  e.target.classList.add("active");
  renderCurrent();
});

const batchSlider = document.getElementById("batch-size");
const batchLabel = document.getElementById("batch-size-label");
batchSlider.addEventListener("input", () => { batchLabel.textContent = batchSlider.value; });

function runBatchComparison() {
  const n = parseInt(batchSlider.value, 10);
  const randomBatch = uniformRandomBatch(n);
  const diverseBatch = stratifiedDiverseBatch(n);
  const randomReport = batchDiversityReport(randomBatch);
  const diverseReport = batchDiversityReport(diverseBatch);

  const container = document.getElementById("entropy-results");
  container.innerHTML = `<div class="entropy-legend">
    <span><span class="swatch" style="background:#C2700C"></span>uniform random</span>
    <span><span class="swatch" style="background:#4338CA"></span>stratified diverse</span>
  </div>`;

  for (const attr of Object.keys(ATTRIBUTES)) {
    const row = document.createElement("div");
    row.className = "entropy-row";
    const rVal = randomReport[attr];
    const dVal = diverseReport[attr];
    row.innerHTML = `
      <span>${attr}</span>
      <div class="entropy-bar-track"><div class="entropy-bar-fill random" style="width:${rVal * 100}%"></div></div>
      <div class="entropy-bar-track"><div class="entropy-bar-fill diverse" style="width:${dVal * 100}%"></div></div>
    `;
    container.appendChild(row);
  }

  const avgRow = document.createElement("div");
  avgRow.className = "entropy-row";
  avgRow.style.fontWeight = "600";
  avgRow.innerHTML = `
    <span>average</span>
    <div class="entropy-bar-track"><div class="entropy-bar-fill random" style="width:${randomReport._average * 100}%"></div></div>
    <div class="entropy-bar-track"><div class="entropy-bar-fill diverse" style="width:${diverseReport._average * 100}%"></div></div>
  `;
  container.appendChild(avgRow);
}

document.getElementById("run-batch").addEventListener("click", runBatchComparison);

// initial render
renderCurrent();
runBatchComparison();
