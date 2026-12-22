# Bullion Leaf P4: Live W10-11C Silicon & Kaggle PVF (`PK-004`)

**Support Mask:** `[1, 0, 0, 0, 0, 1, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_CRT_ATTENUATION_AND_W1011C`
Kaggle `T13` Specimen A1 (`L4`) proves halving gate scores (`0.94 -> 0.47`) preserves `AUROC = 1.0000` while collapsing fixed-threshold recall `100% -> 0%`, explaining `2612.11053`'s `51.4%–67.3%` StrongREJECT drop alongside `0.956–0.993` AUROC. Kaggle `T14` Specimen B (`p_0 = 1/4`, `lambda = 4/3`) pops `5` consecutive OOD attenuation breaches at exact `M_5 = 2^5 = 32 > 20` (`M_4 = 16 < 20`, `NG-REC-73`).

### Ridge `T6_W1011C_LOCAL_K24_AND_KAGGLE_PVF`
Sealed `W10-11C` (`att-f5c0a4fd`, `3` models/`6` pairs) pins exact metrics: zero-shot refusal cosines stay near zero across all `6/6` pairs (`-0.0123..+0.0095` global; `+0.0057..+0.0772` `k = 24`; no binary refusal threshold recorded), while `k = 24` beats global `6/6` on both mean cosine and `rel_l2` for factual (`cos 0.6778..0.7752` vs `0.5928..0.7101`, `rel_l2` delta `-0.2952..-0.1605`) and OOD abstract (`cos 0.1699..0.3053` vs `0.1016..0.2323`, `rel_l2` delta `-0.5574..-0.2376`), with `top1` W/T/L `1/5/0` factual & `3/2/1` OOD, and `ridge_lam20` (`0.6959`) edging `k = 24` (`0.6913`) on `Llama-3-3B -> Qwen2.5-7B`.

## Punched Holes

- `T2_SCISCAPE_NOISE_AND_OUTLIERS` (`0`): routed to [Essay II](../essays/ESSAY_II_SCISCAPE_KNOCKOUTS_AND_LATENT_KNOWLEDGE.md) and [P2](LEAF_P2_SCISCAPE_KNOCKOUTS_AND_OUTLIERS.md).
- `T3_USERSONAS_REPORT_VS_REPLY` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P3](LEAF_P3_USERSONAS_AND_FOUR_LEVELS.md).
- `T4_FOUR_LEVELS_AND_PEAK_INVERSION` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P3](LEAF_P3_USERSONAS_AND_FOUR_LEVELS.md).
- `T5_MEYER_BANDS_NG_RWKV_AND_ATLAS` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P2](LEAF_P2_SCISCAPE_KNOCKOUTS_AND_OUTLIERS.md).
- `T7_M97_FISHER_HOMONYM_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Multi-turn adaptive safety and quantized multi-adapter tests await `U3` and `U5`.
