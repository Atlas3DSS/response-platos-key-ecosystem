# Bullion Leaf P1: Safety Gate Attenuation & W10-11C (`PK-004`)

**Support Mask:** `[1, 0, 0, 0, 0, 1, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_CRT_ATTENUATION_AND_W1011C`
Nguyen et al. (`2612.11053`) lift AdvBench safety to `72.7%–85.3%` (`+-0.4%` utility), yet StrongREJECT OOD drops to `67.3%` (`62.0%` 8L, `51.4%` sans OR-Bench-80k) as gate scores attenuate `0.94 -> 0.45–0.70` despite `0.956–0.993` AUROC (`19.3%` `norm_F(Delta W)/norm_F(W)`, single-turn only). Gupta & Gupta find uniform scaling matches single-state safety, Lie finds fact rotations fail sandbagging/lie/truth probes, Palnitkar documents guardrail erosion, and sealed `W10-11C` (`3` models/`6` pairs) records near-zero refusal cosines (`-0.0123..+0.0095`, no binary refusal threshold recorded, `NG-REC-73`).

### Ridge `T6_W1011C_LOCAL_K24_AND_KAGGLE_PVF`
On `W10-11C` (`att-f5c0a4fd`, `3` models/`6` pairs), local-tangent `k = 24` beats Global Procrustes `6/6` on both mean cosine and `rel_l2` for factual (`cos 0.6778..0.7752` vs `0.5928..0.7101`, `rel_l2` delta `-0.2952..-0.1605`) and OOD abstract (`cos 0.1699..0.3053` vs `0.1016..0.2323`, `rel_l2` delta `-0.5574..-0.2376`), plus `6/6` on Gupta scaling (`0.3578..0.5686`), while `top1` W/T/L is `1/5/0` factual and `3/2/1` OOD, `ridge_lam20` (`0.6959`) beats `k = 24` (`0.6913`) on `Llama-3-3B -> Qwen2.5-7B`, and `k = 24` refusal cosines stay near zero (`<= +0.0772`).

## Punched Holes

- `T2_SCISCAPE_NOISE_AND_OUTLIERS` (`0`): routed to [Essay II](../essays/ESSAY_II_SCISCAPE_KNOCKOUTS_AND_LATENT_KNOWLEDGE.md) and [P2](LEAF_P2_SCISCAPE_KNOCKOUTS_AND_OUTLIERS.md).
- `T3_USERSONAS_REPORT_VS_REPLY` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P3](LEAF_P3_USERSONAS_AND_FOUR_LEVELS.md).
- `T4_FOUR_LEVELS_AND_PEAK_INVERSION` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P3](LEAF_P3_USERSONAS_AND_FOUR_LEVELS.md).
- `T5_MEYER_BANDS_NG_RWKV_AND_ATLAS` (`0`): routed to [Essay III](../essays/ESSAY_III_USERSONAS_FOUR_LEVELS_AND_DIAGNOSTICS.md) and [P2](LEAF_P2_SCISCAPE_KNOCKOUTS_AND_OUTLIERS.md).
- `T7_M97_FISHER_HOMONYM_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Multi-turn adaptive StrongREJECT testing with recalibrated gates awaits `U3`.
