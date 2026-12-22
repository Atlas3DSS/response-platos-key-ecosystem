# L2: Audited 10-Strand Literature & Pre-2009 Ancestor Crosswalk (`PK-004`)

**Slide:** [L1 Slide Box](L1_c3_safety_usersonas_levels_slide_box.md) <- `L2` -> [L3 Conflict Board](L3_adversarial_conflict_board.md)

## Attention Strip (82 words)

This crosswalk verifies the eight pre-2009 M97 ancestors plus two modern safety and mechanistic-interpretability strands across all four frozen Cluster C3 arXiv PDFs (249 total pages: CRT 2612.11053 12 pp., Latent Knowledge Survey 2612.17246 83 pp., Usersonas 2612.29034 126 pp., and Four Levels 2612.06379 28 pp.). Exact word-boundary scans show only 2612.11053 cites Schonemann (1966) in its bibliography, while explicitly disambiguating 2612.17246's two Fisher hits (Matena and Raffel's Fisher-weighted model averaging, not Fisher 1922 statistical sufficiency).

---

## Verified 10-Strand Crosswalk Across All `4` Frozen C3 PDFs (`249` pp.)

| # | Literature / Ancestor Strand | Canonical Anchors | Verified Status Across `4` C3 PDFs (Exact Counts) | Collision with Cluster C3 & Atlas Stack |
|---|---|---|---|---|
| **1** | **Orthogonal Procrustes** | Schönemann (1966); Schönemann & Carroll (1970) | **Cites ONLY in `2612.11053`** (`0` body, `1` bib `[12]`); `0` in remaining `3/4` PDFs. | Schönemann preserves norm yet does not preserve downstream threshold calibration, explaining why CRT keeps `0.956–0.993` AUROC while OOD gate scores attenuate `0.94 -> 0.45–0.70` (`NG-REC-73`). |
| **2** | **Generalized Procrustes Analysis** | John C. Gower (1975) | **Absent (`0/4`)** across all `249` pp. | Directly frames Claire Wang's Sciscape discovery that shared-fact hubs reduce to whitened cross-covariance passing with an empty identity reference (`NG-REC-74`). |
| **3** | **Canonical Correlation & Outliers** | Hotelling (1936 CCA) | **Absent (`0/4`)** across all `249` pp. | Wang's Gemma-3-1B outlier channels (`48%–98%` squared norm halving calibrated CKA) expose unwhitened variance dominance that Hotelling's covariance whitening was built to control (`NG-REC-74`). |
| **4** | **Riemannian Geometry & Holonomy** | Riemann (1854); Cartan (1923) | **Absent (`0/4`)** across all `249` pp. | Explains why single-layer maps fail abstract concepts (`Meyer` middle-layer bands) and OOD safety (`CRT` StrongREJECT `67.3%`) as well as Atlas `GH3` (`91.0% -> 65.28%`). |
| **5** | **Non-Metric MDS** | Kruskal (1964) | **Absent (`0/4`)** across all `249` pp. | Connects AUROC rank invariance (`0.956–0.993`) vs threshold collapse (`0.94 -> 0.45–0.70`) and ordinal vs metric similarity divergence (`NG-REC-73`). |
| **6** | **Composition Algebras** | Hurwitz (1898) | **Absent (`0/4`)** across all `249` pp. | Composing multi-layer CRT weight edits (`19.3%` per-layer `norm_F(Delta W)/norm_F(W)` at 4L, degrading further at 8L `62.0%`) suffers non-commutative composition interference (`NG-REC-73`). |
| **7** | **Statistical Sufficiency & Identifiability** | Fisher (1922); Blackwell (1947) | **Absent (`0/4`)** — `2612.17246`'s `2` `Fisher` hits are **Matena & Raffel Fisher-weighted averaging**, NOT Fisher (1922) sufficiency! | The core missing theorem across all of C3: Yang & Liu's inert-filler probes + high-CKA value dilemmas (`0.73–0.92` vs `+5.7 pp`), Stephenson's `25/25` adult-log / `46%` Sonnet (`26%` GPT-5) child-address split (Santa `83%` vs `51%`), and Wang's `~3/4` noise knockouts all parallel `I(Y; R given Z) != 0` (`NG-REC-75`, `NG-REC-76`). |
| **8** | **Anytime-Valid Sequential Testing** | Ville (1939); Ramdas et al. (2023) | **Absent (`0/4`)** across all `249` pp. | Multi-turn adaptive jailbreaks, iterative guardrail erosion (`Palnitkar`), and sequential elicitation audits require anytime-valid e-process stopping bounds (`U3`, `U5`). |
| **9** | **Refusal Directions & Safety Steering** | Arditi et al. (2024); AdvBench; StrongREJECT; OR-Bench-80k | **Cites** in `2612.11053` and community audits (`Gupta & Gupta`, `Lie`, `Palnitkar`). | Removing OR-Bench-80k collapses CRT StrongREJECT to `51.4%`, Gupta & Gupta match single-state safety with uniform scaling, and `W10-11C` records `0/6` passing pairs on zero-shot refusal transfer (`NG-REC-73`). |
| **10** | **Mechanistic Interpretability & Persona Probing** | Zou et al. (RepE); Marks et al.; Patchscopes; CKA (`Kornblith 2019`) | **Cites** across `2612.17246`, `2612.29034`, `2612.06379`. | C3 decisively proves linear probes and high CKA cannot substitute for causal multi-turn intervention (`NG-REC-75`, `NG-REC-76`), cutting symmetrically against Atlas's `[00]` steering gap. |

## What We Cannot Say

- `certifies_zero_unknowns: false`. Ancestor citation absence across the `4` frozen C3 PDFs (`249` pp.) is verified programmatically and highlights missing statistical/geometric baselines rather than invalidating C3's valuable empirical diagnostics.
