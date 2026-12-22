# L2: Audited 10-Strand Literature & Pre-2009 Ancestor Crosswalk (`PK-001`)

**Slide:** [L1 Slide Box](L1_platos_key_slide_box.md) <- `L2` -> [L3 Conflict Board](L3_adversarial_conflict_board.md)

## Attention Strip (70 words)

This crosswalk verifies ten foundational strands—explicitly anchoring the eight pre-2009 ancestral lineages required by M97 alongside modern representation-alignment literature—against the frozen 22-page Stanford Hazy Research PDF (body pp. 1-14, references pp. 14-22, exact word-boundary counts). Cheng et al. (2026) responsibly cite Schonemann (1966), Schonemann & Carroll (1970), and Gower (1975), while omitting Hotelling (1936), Cartan (1923)/Riemann (1854), Kruskal (1964), Hurwitz (1898), Fisher (1922)/Blackwell (1947), and Ville (1939).

---

## Verified 10-Strand Crosswalk (Checked Against `flagship_platos_key.pdf`, `22` pp.)

| # | Literature / Ancestor Strand | Canonical Anchors | Flagship PDF Status (Exact Counts) | Collision with *Plato's Key* & Atlas Stack |
|---|---|---|---|---|
| **1** | **Orthogonal & Similarity Procrustes** | Schönemann (1966); Schönemann & Carroll (1970) | **Cites** `Schönemann` (`3` hits: p. `4` `[30]` body -> bib p. `10`; p. `19` `[128,129]` App -> bib p. `17`). | Flagship cites both, yet implements `s_rms = norm_F(Y)/norm_F(X)` (`maps.py:296-301`) rather than Schönemann–Carroll's `s_tr` (`TraceProcrustes`, `maps.py:304-311`), exposing why MSE optimality breaks RMSNorm shells (`NG-REC-61`). |
| **2** | **Generalized Procrustes Analysis (GPA)** | Gower (1975) | **Cites** `Gower` (`1` name hit bib `[116]` p. `16`; cited `[116,117]` p. `7` body). | Used for the 12-model `r = 1,536` shared space (`37.77%`, §4.2 pp. `6–7` + App/Table 5), yet Gower's exact convergence minimizes sum-of-squares under least-squares scaling—not `s_rms`—and GPA beats validation-selected direct maps on only `33/132` pairs (`NG-REC-62`). |
| **3** | **Canonical Correlation & Anisotropic Alignment** | Hotelling (1936 CCA) | **Absent** (`Hotelling` `0` across all `22` pp.: body `1–8`, refs `8–17`, App `18–22`). | Hotelling CCA solves exact invertible anisotropic maps (`rho = (1, 1)`, OLS `SSE = 0`) where orthogonal Procrustes suffers `40.10%` relative SSE (`L5 Proof B`), paralleling why rescaled Ridge (`40.83%`, `84/132`) and MLP (`41.16%`, `87/132`) beat *Plato's Key* (`NG-REC-61`). |
| **4** | **Differential Geometry, Connections & Holonomy** | Riemann (1854); Cartan (1923); Weyl (1918) | **Absent** (`Riemann` `0`, `Cartan` `0`, `Weyl` `0` across all `22` pp.). | Global flat charts cannot remove path-dependent holonomy (`S^2` octant `norm_F(Q - I_2)/sqrt(2) = sqrt(2)`), paralleling `-78.70%` 4-hop disjoint decay (`NG-REC-63`) AND Atlas's `GH3` OOD drop (`91.0% -> 65.28%`). |
| **5** | **Non-Metric MDS & Ordinal Stress** | Kruskal (1964) | **Absent** (`Kruskal` `0` across all `22` pp.). | Shows monotone rank preservation (`relative_rep_rescaled` `41.43%`, beating *Plato's Key* `90/132`) needs neither Euclidean isometry nor exact distance conservation; global metric fits misweight radial outliers. |
| **6** | **Composition Algebras & Non-Commutativity** | Hurwitz (1898) | **Absent** (`Hurwitz` `0` across all `22` pp.). | Normed division algebras end at `d in {1, 2, 4, 8}`, losing commutativity at `4` and associativity at `8`; in `d >= 3`, `O(d)` is generally non-abelian so composed pairwise rotations are order- and path-dependent (`NG-REC-63`). |
| **7** | **Statistical Sufficiency & Experimental Comparison** | Fisher (1922); Blackwell (1947); Rao (1945) | **Absent** (`Fisher` `0`, `Blackwell` `0`, `Rao` `0` across all `22` pp.). | Proves `I(Y; R given Z) = 0` sufficiency is orthogonal to variance-weighted geometry (`L5 Proof C`: `CKA = 0.999999995` at zero signal), paralleling why `Procrustes dist` (`9.08%`) and `CKA` (`26.61%`) collapse (`NG-REC-63`). |
| **8** | **Anytime-Valid Sequential Testing** | Ville (1939); Shafer & Vovk (2019); Ramdas et al. (2023) | **Absent** (`Ville` `0`, `Shafer` `0`, `Ramdas` `0` across all `22` pp.). | `132` directed pairs share `12` base models and reuse validation layers without anytime multiplicity bounds; Ville e-processes (`M_t >= 20`) govern `W10-11M` (`M_t = 93.7..404.3`) and Stage-0 gates (`U1-U5`). |
| **9** | **Platonic Representation & Relative Representations** | Huh et al. (2024 PRH); Moschella et al. (2023); Kornblith et al. (2019 CKA) | **Cites** `Huh`, `Moschella`, `Kornblith` (body + bib). | *Plato's Key* decisively upgrades static CKA/mKNN PRH correlations into live causal patching, while exposing that `relative_rep_rescaled` beats orthogonal Procrustes on `90/132` pairs once norm-rescaled! |
| **10** | **Model Stitching, Patching & Latent Knowledge** | Lenc & Vedaldi (2015); Bansal et al. (2021); Ghandeharioun et al. (2024 Patchscopes) | **Cites** `Lenc`, `Bansal`, `Ghandeharioun` (body + bib). | Grounds single-layer activation patching and `e2e_kl_stitching`, yet single-layer patching collides with multi-layer readout (Vernij), BOS-less sinks, and clean unseen-answer dark-memory control gaps (`NG-REC-64`). |

## What We Cannot Say

- `certifies_zero_unknowns: false`. Ancestor citation absence in the 22-page PDF is verified programmatically via exact word-boundary regexes and implies historical omission, not empirical falsification of every flagship claim; every ancestral rule is equally tested against finite-precision silicon (`M97`).
