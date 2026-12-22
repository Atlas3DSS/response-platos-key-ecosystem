# Bullion Leaf P4: Silicon Maze Boundary & Kaggle PVF (`PK-001`)

**Support Mask:** `[1, 0, 0, 0, 0, 1, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_SRMS_RADIAL_VS_MSE`
Exact-rational Kaggle `T13` Specimen A1 (`L4`) verifies `s_tr = 3/5` (`MSE = 16/25 = 0.64`, `40%` norm drop) vs `s_rms = 1` (`MSE = 4/5 = 0.80`, `1.25x` worse MSE, `1.00` radial norm), paralleling both *Plato's Key*'s `131/132` win over `ls_procrustes` and Atlas `Wall 5`'s unnormalized adapter blow-up (`K=12` `+12.62598` Qwen / `+3.62951` Llama, `NG-REC-61`). Anytime Ville Specimen B (`T14`) crosses `M_8 = (3/2)^8 = 25.6289 > 20` on 8 consecutive block wins.

### Ridge `T6_SILICON_MAZE_AND_ATLAS_00`
*Plato's Key*'s 132-pair PCA sweep (`r = 64` retains `41.0%`, `16.06%`; `r = 512` `97.2%`) directly bounds Atlas's `k = 64` INT4 hub (`141/144` author retrieval, `0/4` global Wikipedia collars, `0/12` `lm_head`, `[00]` unverified live logit steering, `91.0% -> 65.28%` OOD `GH3`, `7/12` hybrid `SA3`). On sealed live-silicon `W10-11M` (`maze-nogood-boundary-transfer@6e4d21d92825`, `N = 100` anchors, `20` mazes/`10` unseen, `12 x 20` decisions), global Procrustes (`97.92% / 82.50% / 96.67%`) beats under-sampled `k = 20` local (`96.67% / 73.33% / 95.21%`, `Ville M_t = 93.72..404.27`) except into `Llama-3-3B` (`95.00%` local vs `91.67%` global mean: `90/95/90`), whereas the separate curved gauge fixture (`6e4d21d92825`, `H_3 = 2.6131`) flips to `100%` local vs `40%` global (`U1`, `U5`).

## Punched Holes

- `T2_HOTELLING_CCA_ANISOTROPY` (`0`): routed to [Essay II](../essays/ESSAY_II_ASYMMETRY_WIDTH_AND_RANK.md) and [P1](LEAF_P1_RADIAL_NORM_AND_PROCRUSTES.md).
- `T3_CARTAN_HOLONOMY_AND_CHAINS` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P2](LEAF_P2_CURVATURE_HOLONOMY_AND_CHAINS.md).
- `T4_FISHER_SUFFICIENCY_CKA` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P3](LEAF_P3_SUFFICIENCY_AND_DARK_CONTROLS.md).
- `T5_DARK_MEMORY_CONTROL_GAP` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P3](LEAF_P3_SUFFICIENCY_AND_DARK_CONTROLS.md).
- `T7_M97_ANCESTOR_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Closing Atlas `[00]` live cross-family logit steering on Wikidata `8,800` facts awaits `U5`.
