# Bullion Leaf P2: Curvature, Holonomy & Multi-Hop Chains (`PK-001`)

**Support Mask:** `[0, 1, 1, 0, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_HOTELLING_CCA_ANISOTROPY`
Across `66` unordered pairs in `transfer_12x12.csv`, transfer is directionally asymmetric (`median 4.08 pp` raw, max `15.73 pp`; retention asymmetry max `22.87 pp`), and `4/5` lowest-retention pairs target `qwen2.5-1.5b` (`d = 1,536`, `56.63%–58.24%`). Because intermediate width `d_B` caps composite rank and Hotelling CCA (`1936`) exposes anisotropic scaling outside `O(d)` (`40.10%` orthogonal SSE on `diag(10, 1)`), global flat charts lose accuracy asymmetrically across heterogeneous widths (`NG-REC-62`).

### Ridge `T3_CARTAN_HOLONOMY_AND_CHAINS`
Cartan (1923) parallel transport around an `S^2` geodesic octant yields exact holonomy `Q_cycle = [[0,-1],[1,0]]` (`norm_F(Q - I_2)/sqrt(2) = sqrt(2)`), and Hurwitz (1898) confirms non-commutativity of orthogonal composition for `d >= 3`. In `paper_summary.json`, overlapping `1,320` triples retain `97.85%` (`41.63%` vs `42.60%`), yet `143` entity-disjoint triples drop to `73.33%` (`26.77%` vs `36.87%`) and `12` disjoint multi-hop paths collapse `-78.70%` across four hops (`34.88% -> 25.17% -> 14.40% -> 7.43%`). Meanwhile `r = 1,536` GPA (`37.77%`) beats validation-selected pairwise (`40.34%`) on only `33/132` pairs (`NG-REC-63`).

## Punched Holes

- `T1_SRMS_RADIAL_VS_MSE` (`0`): routed to [Essay I](../essays/ESSAY_I_RADIAL_SHELL_VS_MSE.md) and [P1](LEAF_P1_RADIAL_NORM_AND_PROCRUSTES.md).
- `T4_FISHER_SUFFICIENCY_CKA` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P3](LEAF_P3_SUFFICIENCY_AND_DARK_CONTROLS.md).
- `T5_DARK_MEMORY_CONTROL_GAP` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P3](LEAF_P3_SUFFICIENCY_AND_DARK_CONTROLS.md).
- `T6_SILICON_MAZE_AND_ATLAS_00` (`0`): routed to [Essay II](../essays/ESSAY_II_ASYMMETRY_WIDTH_AND_RANK.md) and [P4](LEAF_P4_SILICON_MAZE_AND_KAGGLE_PVF.md).
- `T7_M97_ANCESTOR_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Separating intrinsic curvature holonomy from finite-sample SVD estimation error across disjoint multi-hop chains awaits `U2`.
