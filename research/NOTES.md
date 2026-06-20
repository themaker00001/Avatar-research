# Research Notes

## Related work (seed list — read these, don't just cite the abstracts)

### Color harmony / aesthetic preference
- Palmer & Schloss, *Aesthetic response to color combinations: preference,
  harmony, and similarity*, Attention, Perception & Psychophysics, 2011.
  Foundational empirical study on what makes color pairs "harmonious" —
  good grounding for why complementary/analogous schemes are a reasonable
  starting hypothesis.
- Palmer, Schloss & Heinemann, *Semantic Effects on Aesthetic Preference for
  Color Harmony in Visual Displays*, Journal of Vision, 2012.
- A 2023 arXiv paper proposes quantitatively predicting color harmony and preference using fuzzy similarity comparisons over large color-pair datasets — relevant if you want to cite a more
  computational approach alongside the classic Itten/Moon-Spencer theory.
- A 2024 ACM TAP paper combines a neural network with a probabilistic model to predict personalized color-theme ratings, framed as the first quantitative study correlating individual aesthetic preference with color harmony for five-color themes. Useful
  to cite when you discuss why a single fixed "harmony score" might not fit
  everyone, and as a future-work direction (personalization).
- Moon & Spencer's classical aesthetic measurement theory is the most-cited
  quantitative framework for color harmony scoring — worth a paragraph in
  your related work even though this project uses a simpler rule-based
  (hue-offset) approach rather than their full formula.

### Avatar diversity / representation
- A study on avatar-based diversity in telexistence/AR/VR settings found users generally preferred photorealistic, humanlike full-body avatar representations of others, and notes non-White-looking avatars have historically been severely underrepresented in popular virtual spaces — this is your strongest motivating citation
  for *why* representational diversity in avatar systems is a real problem,
  not a hypothetical one.
- Related work has found that non-white participants shown white-presenting avatars reported lower willingness to express their identity and reduced sense of belonging — good for your introduction's
  motivation section.
- A 2025 paper introduces the Avatar Diversity Perception Scale (ADPS), a 23-item three-dimensional measure covering perceived heterogeneity, diversity concerns, and context-dependent diversity — directly useful: your entropy
  metric is one objective proxy for their "perceived heterogeneity"
  dimension; cite this to position your metric within an existing framework
  rather than inventing diversity measurement from scratch.
- DivAvatar (2024) addresses the problem that text-to-3D avatar generation pipelines tend to converge to less varied outputs, motivating their diverse-generation framework — useful parallel: their problem (generative
  collapse) is the 3D-diffusion analogue of what uniform random sampling
  risks in a discrete attribute system like yours, just for a different
  reason (sampling bias vs. model collapse).

**Action item:** read the ADPS paper and the Palmer & Schloss paper in full
before writing your related work section — these two are doing the most
work for your motivation and should not just be summarized from search
snippets.

## Evaluation plan

### Color harmony question
- Generate N paired avatars (same attributes, two palettes: harmony vs.
  random baseline) — `research/evaluate.py` already does this.
- Distribute as a short survey (Google Form, side-by-side images,
  left/right randomized to avoid position bias) asking which palette looks
  "more intentional / pleasing."
- Target ~30+ responses minimum for a defensible (if small) result.
- Analysis: simple proportion test (% preferring harmony vs. 50% chance) —
  add a chi-square or binomial test if you want a p-value for the writeup.

### Diversity question
- No survey needed — diversity is measured directly from generated batches
  via normalized Shannon entropy (already implemented and validated:
  initial run showed stratified sampling beating uniform random by ~13% at
  batch size 12 — gap shrinks as batch size grows, which is expected and
  worth discussing in the writeup as a finding in itself).
- Worth reporting: how the gap changes across batch sizes (run
  `evaluate.py` with a few different `batch_size` values and plot it).

## Running log

- **Week 1, Day 1:** Project scaffolded. Taxonomy, color harmony module,
  diversity sampler, SVG compositor, and web demo all working end-to-end.
  Initial diversity comparison run: uniform random avg normalized entropy
  0.879 vs. stratified diverse 0.991 at batch_size=12, trials=200.
- **Next:** draw real part assets to replace placeholder geometric shapes
  (see `assets/parts/`); run the color harmony survey; read the two
  flagged papers in full.
