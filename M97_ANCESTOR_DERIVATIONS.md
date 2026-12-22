# M97 Pre-2009 Ancestor Derivations, Inscribed `n`-Gon Invariant & 16-PDF Matrix

> **M97 Consensus Discourse Anchor (Contestable — Never Dictate):**
> *"We stress-test contemporary systems directly. We learn from the past. We thank the present. And we break apparent compactness upon surviving foundational theorems."*
> *(Symmetric `S=0` anti-chronocentrism: every claim—modern, ancestral, or Atlas's own—stands or falls on falsifiable proof and live-silicon measurements.)*

**Navigation:** [Main Hub](README.md) · [G0 Inventory](ECOSYSTEM_G0_INVENTORY.md) · [Acknowledgements](ACKNOWLEDGEMENTS.md)

## 1. Symmetric Anti-Chronocentrism & Inscribed Regular `n`-Gon Reference Frame

`M97` is a **contestable discourse discipline**, never an appeal to authority. Neither novelty (`2026` arXiv) nor antiquity (`1854–1975` theorems) grants immunity: every modern claim, every ancestral theorem, and every Atlas silicon result is subjected to the exact same `S=0` falsification bar.

On a unit circle `S^1` (radius `1`, circumference `2 pi = 6.283185`), an inscribed regular `n`-gon approximates curved transport by `n` flat Euclidean chords. Each chord preserves straight-line secant length `2 sin(pi/n)` while understating arc length by `1 - P_n / (2 pi)` and incurring radial sagitta defect `1 - cos(pi/n)` (a structural geometric analogy for global flat Procrustes vs piecewise local tangent charts on curved representation manifolds, rather than a demonstrated causal law of LLM weights):

| Sides `n` | Chord `2 sin(pi/n)` | Inscribed Perimeter `P_n` | Arc Ratio `P_n / (2 pi)` | Radial Sagitta `1 - cos(pi/n)` |
|---:|---:|---:|---:|---:|
| `3` | `1.732051` | `5.196152` | `0.826993` | `0.500000` |
| `4` | `1.414214` | `5.656854` | `0.900316` | `0.292893` |
| `6` | `1.000000` | `6.000000` | `0.954930` | `0.133975` |
| `8` | `0.765367` | `6.122935` | `0.974495` | `0.076120` |
| `12` | `0.517638` | `6.211657` | `0.988616` | `0.034074` |
| `24` | `0.261052` | `6.265257` | `0.997147` | `0.008555` |

*Silicon Symmetry Test:* When intrinsic curvature is low (`W10-11M` flat English mazes, `N = 100` anchors, `20` mazes/`10` unseen), a single global map (`Global Procrustes`, `97.92%`) beats local tangent charts (`k = 20`, `96.67%`, except Llama-bound `95.00%` local vs `91.67%` global mean: `90/95/90`) — consistent with an untested finite-sample bias-variance hypothesis (small-neighborhood variance exceeding flat bias). Conversely, in the separate curved gauge fixture (`maze-nogood-boundary-transfer@6e4d21d92825`, `H_3 = 2.6131`, absent from `w10_11_M`) and `W10-11E` RoPE+GQA shift, global maps degrade (`40%`, `rel_l2 = 1.2315`) while multi-chart local tangents rescue geometry (`100%`, `rel_l2 = 0.8540`).

## 2. Eight Pre-2009 Ancestors & Exact Silicon Collisions (Structural Analogies & Mathematical Parallels)

1. **Peter H. Schönemann (1966) & Schönemann–Carroll (1970) — Orthogonal & Similarity Procrustes:** Given centered nonzero matrices `X, Y` (`norm_F(X) > 0`, `Tr(S) > 0`), in equal or widening dimensions (`d_A <= d_B`, where `norm_F(X R) = norm_F(X)`), `R* = U V^T` from `SVD(X^T Y) = U S V^T` minimizes unscaled `norm_F(X R - Y)^2` with unique positive scale `s_ls = s_tr = Tr(S) / norm_F(X)^2` (under width reduction `d_A > d_B`, SVD maximizes `Tr(R^T X^T Y)` rather than necessarily minimizing unscaled residual—e.g. `X = ((2,0),(-2,0),(0,1),(0,-1)), Y = (0.5,-0.5,0,0)` gives SVD `e_1` `SSE = 4.5 > e_2` `2.5`—and for fixed `R`, `s_ls = Tr(S)/norm_F(X R)^2` and `s_tr` can differ). *Parallel:* Stanford Hazy Research's *Plato's Key* (`maps.py:296-301`) uses radial-shell matching `s_rms = norm_F(Y) / norm_F(X)` instead of `TraceProcrustes` `s_tr` (`maps.py:304-311`), winning `131/132` pairs (`40.00%` vs `37.59%`) while paying `1.25x` worse MSE on our exact `8x2` witness (`PK-001 L5 Proof A`, `NG-REC-61`). Yet norm-rescaling alone lifts `Relative-Rep` (`41.43%`), `MLP` (`41.16%`), and `Ridge` (`40.83%`) above orthogonal Procrustes.
2. **John C. Gower (1975) — Generalized Procrustes Analysis (GPA):** Minimizing `sum norm_F(X_i R_i - X_j R_j)^2` over `R_i in O(d)` is invariant under simultaneous right gauge rotation `R_i -> R_i Q` (`Q in O(d)`). *Parallel:* Frames why *TransLatent* (`2612.09098` pp. `1–2, 9`) aligns `478/507` SAE features across `6` core models (`15` pairs) while matched individual neurons yield `0.06` median write cosine (`NG-REC-69`), why Claire Wang's model-free identity hub retains `94.8%` on shared facts (`~7%` disjoint), and why flagship `r = 1,536` GPA beats validation-selected pairwise maps on only `33/132` pairs (`NG-REC-62`).
3. **Harold Hotelling (1936) — Canonical Correlation Analysis (CCA):** Exact whitening solves invertible anisotropic linear maps `Y = X A` (full-rank `X`) with canonical correlations `rho = (1, ..., 1)` and exact OLS (`lambda = 0`) `SSE = 0` (while positive-lambda Ridge `SSE -> 0+` as `lambda -> 0+`). *Parallel:* On `Y = X diag(10, 1)`, orthogonal Procrustes suffers `81/202 = 40.10%` relative SSE (`45.21%` under `s_rms`, `PK-001 L5 Proof B`). Parallels why Eren Gölge's audio codecs (`EnCodec`/`DAC`/`Mimi`) favor Ridge over orthogonal Procrustes (`NG-REC-68`) and why Claire Wang's Gemma-3-1B outlier channels (`48%–98%` squared norm) halve unwhitened CKA (`NG-REC-74`).
4. **Bernhard Riemann (1854) & Élie Cartan (1923) — Local Tangent Frames & Curvature Holonomy:** Parallel transport around a closed loop on a curved manifold rotates tangent vectors by a path-dependent holonomy element (`S^2` octant loop: `norm_F(Q - I_2) / sqrt(2) = sqrt(2)`). *Analogy:* Parallels *Plato's Key*'s `-78.70%` 4-hop entity-disjoint decay (`34.88% -> 7.43%`, `NG-REC-63`), Atlas's OOD `GH3` drop (`91.0% -> 65.28%`), `W10-11F` 3-cycle holonomy (`H_3 = 0.0700..0.0855`, OOD `0.5726`), and `W10-11M`'s flat vs separate curved-fixture crossover (`NG-REC-72`).
5. **Joseph B. Kruskal (1964) — Non-Metric Multidimensional Scaling & Ordinal Stress:** Rank/order preservation requires strictly weaker geometry than Euclidean isometry. *Analogy:* Parallels both why `relative_rep_rescaled` beats orthogonal Procrustes on `90/132` pairs (`41.43%`, `NG-REC-61`) and why *CRT* (`2612.11053`) preserves rank-invariant `0.956–0.993` AUROC while fixed-threshold StrongREJECT safety drops to `51.4%–67.3%` under gate attenuation `0.94 -> 0.45–0.70` (`NG-REC-73`).
6. **Adolf Hurwitz (1898) — Composition Algebras (`d in {1, 2, 4, 8}`):** Normed division algebras terminate at dimension `8`, losing commutativity at `4` (quaternions) and associativity at `8` (octonions); for `d >= 3`, `O(d)` is generally non-abelian (generic rotations do not commute, though rotations sharing an invariant plane can). *Analogy:* Parallels order-sensitive error accumulation in composed pairwise chains (`k = 1..4`, `NG-REC-63`) and multi-layer CRT weight edits (`19.3%` per-layer `norm_F(Delta W)/norm_F(W)` at 4L degrading further to `62.0%` at 8L, `NG-REC-73`).
7. **Ronald A. Fisher (1922) & David Blackwell (1947) — Statistical Sufficiency (`I(Y; R | Z) = 0`):** A geometric representation `Z` with near-unit variance overlap can still discard the minimal sufficient statistic for task `Y`. *Parallel:* Exact witness (`PK-001 L5 Proof C`) constructs linear `CKA = 0.9999999950` at `I(Y; B) = 0` (`50%` chance) vs `CKA = 0.0001000000` at `100%` accuracy—paralleling flagship `Procrustes dist` `9.08%` collapse (`NG-REC-63`), *Universal Neuralese*'s null KV gain over `16` copied words (`NG-REC-70`), *Usersonas*' `25/25` adult log vs `46%` Sonnet (`26%` GPT-5) child address (`NG-REC-75`), *Four Levels*' `0.73–0.92` CKA at `+5.7 pp` lift (`NG-REC-76`), and Atlas's `[00]` retrieval-vs-steering gap.
8. **Jean Ville (1939) — Anytime-Valid Supermartingale E-Processes:** For any nonnegative supermartingale `M_t` with `M_0 = 1`, `P(exists t >= 1: M_t >= 1/alpha) <= alpha` holds uniformly over arbitrary stopping times. *Application:* Governs `retain90` donor-bleed rejection (`7/50`: `M_50 = 2,681.59 > 20` vs `p_0 = 2%`, `18.59 < 20` vs `5%`, `NG-REC-67`), `W10-11M` (`M_t = 93.72..404.27`), and all Stage-0 `U1-U5` sequential falsification gates.

## 3. Exact 16-PDF (`545` pp.) Pre-2009 Ancestor Matrix & Homonym Disambiguation

Verified via spacing-diaeresis-normalized regexes on Poppler text extractions across all `16` frozen PDFs (`545` total pages), cross-checked on rendered pages where diacritic splits occur (`2612.08683` p. `2` & p. `17` `[34]` `Sch¨onemann`). True pre-2009 ancestor presence after homonym filtering: `Schönemann` **`4/16`**, `Gower (1975)` **`2/16`**, `Riemann` **`1/16`**, and `Hotelling`, `Cartan`, `Kruskal`, `Hurwitz`, `Fisher (1922) sufficiency`, `Blackwell`, `Ville (1939)` = **`0/16`**:

| Frozen PDF Slug | Unit | Pages | Schönemann | Gower (raw) | Riemann | Fisher (raw) | Ville (raw) | Hot/Car/Kru/Hur/Bla | Homonym / Verification Note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `arxiv_2612.01594` | `PK-002` | `24` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `arxiv_2612.02712` | `PK-002` | `59` | `0` | `1` | `11` | `0` | `0` | `0` | Gower hit is Robert M. Gower (2025 Polar Express), NOT John C. Gower (1975 GPA); Riemann(ian) = 11 hits. |
| `arxiv_2612.06379` | `PK-004` | `28` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `arxiv_2612.08683` | `PK-003` | `18` | `1` | `0` | `0` | `0` | `0` | `0` | Schonemann cited explicitly p.2 [34] and bib p.17 [34] (Peter H. Schonemann 1966; spacing diaeresis Sch¨onemann in Poppler text). |
| `arxiv_2612.09098` | `PK-003` | `40` | `0` | `2` | `0` | `0` | `0` | `0` | Exact match |
| `arxiv_2612.11053` | `PK-004` | `12` | `1` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `arxiv_2612.12233` | `PK-002` | `17` | `0` | `0` | `0` | `0` | `1` | `0` | Ville hit is coauthor Ville Komulainen, NOT Jean Ville (1939 supermartingale). |
| `arxiv_2612.15723` | `PK-002` | `23` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `arxiv_2612.17246` | `PK-004` | `83` | `0` | `0` | `0` | `2` | `0` | `0` | Fisher hits (2) are Matena & Raffel Fisher-weighted averaging, NOT Fisher (1922) sufficiency. |
| `arxiv_2612.18595` | `PK-002` | `5` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `arxiv_2612.22508` | `PK-002` | `5` | `2` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `arxiv_2612.29034` | `PK-004` | `126` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `code_vernij_platos_imprint_pdf` | `PK-003` | `6` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `flagship_platos_key` | `PK-001` | `22` | `3` | `1` | `0` | `0` | `0` | `0` | Exact match |
| `writeup_ide_weight_edits_pdf` | `PK-003` | `60` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |
| `writeup_reid_symposion_pdf` | `PK-002` | `17` | `0` | `0` | `0` | `0` | `0` | `0` | Exact match |

## What We Cannot Say

- `certifies_zero_unknowns: false`. Text-extraction regex absence across the `16` frozen PDFs (`545` pp.) is bounded by PDF text-layer encoding (e.g. ligatures or non-ASCII diacritics not normalized by our pattern, as illustrated by `Sch¨onemann` in `2612.08683`), documents citation coverage rather than empirical invalidity, and treats all ancestral mappings above as structural mathematical parallels/analogies rather than demonstrated causal explanations of LLM internals (`M97`).
