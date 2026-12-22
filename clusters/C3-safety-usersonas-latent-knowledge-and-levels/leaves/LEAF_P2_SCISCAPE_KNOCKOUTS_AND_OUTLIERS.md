# Bullion Leaf P2: Sciscape Knockouts, Outliers & Cross-Paradigm Gaps (`PK-004`)

**Support Mask:** `[0, 1, 0, 0, 1, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_SCISCAPE_NOISE_AND_OUTLIERS`
Claire Wang's `21` *Sciscape* reports show norm-matched noise recovers `~3/4` dark memories on `0.5–1B` Qwen, recipient mean-key writing recovers `9.3%` (`knockout ratio 1.34`), shared-fact hubs pass with a model-free identity reference (`94.8%` -> `~7%` disjoint), and `Gemma-3-1B` outlier coordinates carry `48%–98%` of key squared norm, halving calibrated CKA—reinforcing Shen et al. (`2612.17246`) on elicitation vs new learning (`NG-REC-74`).

### Ridge `T5_MEYER_BANDS_NG_RWKV_AND_ATLAS`
Meyer (Dec 21 Part 2) lifts `2/5` abstract concepts above baseline (plus a third directional, `n = 10`) via middle-layer bands where single layers stall, and Ng transfers `70.5%` (`124/176`) across attention-free `RWKV-7 -> Llama-3.2`. Both challenge Atlas's single-layer `GH3` (`91.0% -> 65.28%`), `SA3` hybrid drop (`7/12`), missing Wang null controls, and unverified `[00]` live steering (`U1`, `U2`).

## Punched Holes

- `T1_CRT_ATTENUATION_AND_W1011C` (`0`): routed to [Essay I](../essays/ESSAY_I_SAFETY_CRT_AND_W1011C.md) and [P1](LEAF_P1_SAFETY_ATTENUATION_AND_W1011C.md).
- `T3_USERSONAS_REPORT_VS_REPLY` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P3](LEAF_P3_USERSONAS_AND_FOUR_LEVELS.md).
- `T4_FOUR_LEVELS_AND_PEAK_INVERSION` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P3](LEAF_P3_USERSONAS_AND_FOUR_LEVELS.md).
- `T6_W1011C_LOCAL_K24_AND_KAGGLE_PVF` (`0`): routed to [Essay I](../essays/ESSAY_I_SAFETY_CRT_AND_W1011C.md) and [P4](LEAF_P4_SILICON_W1011C_AND_KAGGLE_PVF.md).
- `T7_M97_FISHER_HOMONYM_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Paired donor-only noise/outlier controls across Atlas LTPH and `RWKV-7 -> Llama` await `U1` and `U2`.
