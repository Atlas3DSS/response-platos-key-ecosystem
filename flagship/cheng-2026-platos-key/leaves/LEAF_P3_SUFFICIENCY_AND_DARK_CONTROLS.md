# Bullion Leaf P3: Fisher Sufficiency & Dark-Memory Controls (`PK-001`)

**Support Mask:** `[0, 0, 0, 1, 1, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T4_FISHER_SUFFICIENCY_CKA`
Fisher's (1922) sufficiency criterion (`I(Y; R | Z) = 0`) breaks variance-weighted geometry: on our exact 4-sample witness (`L5 Proof C`), a `100x` orthogonal nuisance gives `Linear CKA(A, B) = 0.9999999950` at `50%` chance (`I(Y; B) = 0`), whereas the rank-1 sufficient readout has `Linear CKA(A, C) = 0.0001000000` at `100%` accuracy. Across `132` pairs (`paper_summary.json`), `Procrustes distance` layer selection collapses `4.44x` (`9.08%` vs `40.34%` validation), `CKA` drops to `26.61%`, `mKNN-nullcal` to `26.92%`, picking `L_B <= 2` on `19–44` pairs (`NG-REC-63`).

### Ridge `T5_DARK_MEMORY_CONTROL_GAP`
Across `19,715` recipient misses (`9,399` dark = `47.67%`, `10,316` other), Cheng et al.'s headline `24.49%` recovery occurs on `failing_prompt` where `relation_mean_state` hits `9.16%` (`unrotated 8.78%`, `random_rot 8.56%`, net `+15.33 pp`) and `all_other_failures` hit `15.86%` (net `+12.78 pp`, only `2.55 pp` differential!). On clean `different_entity_prompt` (`controls <= 0.62%`), `all_dark` drops to `15.49%` (`+0.39 pp` over within-model `15.10%`) and `unseen_answer_dark` (`n = 3,091`) scores `9.12%`, **`-2.69 pp` below** within-model `11.81%` (`NG-REC-64`).

## Punched Holes

- `T1_SRMS_RADIAL_VS_MSE` (`0`): routed to [Essay I](../essays/ESSAY_I_RADIAL_SHELL_VS_MSE.md) and [P1](LEAF_P1_RADIAL_NORM_AND_PROCRUSTES.md).
- `T2_HOTELLING_CCA_ANISOTROPY` (`0`): routed to [Essay II](../essays/ESSAY_II_ASYMMETRY_WIDTH_AND_RANK.md) and [P1](LEAF_P1_RADIAL_NORM_AND_PROCRUSTES.md).
- `T3_CARTAN_HOLONOMY_AND_CHAINS` (`0`): routed to [Essay III](../essays/ESSAY_III_SIMILARITY_HOLONOMY_AND_DARK_MEMORIES.md) and [P2](LEAF_P2_CURVATURE_HOLONOMY_AND_CHAINS.md).
- `T6_SILICON_MAZE_AND_ATLAS_00` (`0`): routed to [Essay II](../essays/ESSAY_II_ASYMMETRY_WIDTH_AND_RANK.md) and [P4](LEAF_P4_SILICON_MAZE_AND_KAGGLE_PVF.md).
- `T7_M97_ANCESTOR_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Randomized donor-exclusive dark-memory causality on clean prompts and zero-validation causal layer selectors await `U3` and `U4`.
