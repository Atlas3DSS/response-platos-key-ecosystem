# Bullion Leaf P1: Radial-Shell Conservation & Anisotropy (`PK-001`)

**Support Mask:** `[1, 1, 0, 0, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_SRMS_RADIAL_VS_MSE`
Inspecting `HazyResearch/platos-key` (`maps.py:296-301` vs `TraceProcrustes` `304-311`) and `map_baselines_12x12.csv` shows that *Plato's Key* sets `s_rms = norm_F(Y)/norm_F(X)` rather than Schönemann & Carroll's (1970) least-squares minimizer `s_tr = Tr(S)/norm_F(X)^2`, beating `ls_procrustes` on `131/132` pairs (`40.00%` vs `37.59%`, `+2.41 pp`). Our exact `8 x 2` rational witness proves `s_rms` pays `5/4 = 1.25x` worse Euclidean MSE (`0.80` vs `0.64`) to avoid `40%` radial norm shrinkage, matching `Atlas Bridge 3` RMSNorm shell conservation. Crucially, applying the same norm rescaling lifts unrescaled Relative-Rep (`35.60% -> 41.43%`, `90/132`), MLP (`35.95% -> 41.16%`, `87/132`), and Ridge (`36.00% -> 40.83%`, `84/132`) strictly above *Plato's Key* (`NG-REC-61`).

### Ridge `T2_HOTELLING_CCA_ANISOTROPY`
Hotelling (1936) canonical correlation analysis solves exact anisotropic maps `Y = X diag(10, 1)` (full-rank `X`) with `rho = (1, 1)` and zero OLS (`lambda = 0`) SSE, whereas orthogonal Procrustes incurs `81/202 = 40.10%` relative SSE under `s_tr = 11/2` (`45.21%` under `s_rms`). Empirically across `66` unordered pairs in `transfer_12x12.csv`, directional asymmetry reaches median `4.08 pp` raw (max `15.73 pp`: `gemma2-27b <-> granite3.1-2b`) and up to `22.87 pp` retention (`granite3.1-2b <-> qwen2.5-14b`), with `qwen2.5-1.5b` (`d = 1,536`) occupying `4/5` worst pairs (`56.63%–58.24%`, `NG-REC-62`).

## Punched Holes

- `T3_CARTAN_HOLONOMY_AND_CHAINS` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P2](LEAF_P2_CURVATURE_HOLONOMY_AND_CHAINS.md).
- `T4_FISHER_SUFFICIENCY_CKA` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P3](LEAF_P3_SUFFICIENCY_AND_DARK_CONTROLS.md).
- `T5_DARK_MEMORY_CONTROL_GAP` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P3](LEAF_P3_SUFFICIENCY_AND_DARK_CONTROLS.md).
- `T6_SILICON_MAZE_AND_ATLAS_00` (`0`): routed to [Essay II](../essays/ESSAY_II_ASYMMETRY_WIDTH_AND_RANK.md) and [P4](LEAF_P4_SILICON_MAZE_AND_KAGGLE_PVF.md).
- `T7_M97_ANCESTOR_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Small-sample (`n <= 64`) orthogonal vs rescaled-Ridge dominance remains unmeasured until `U1` runs.
