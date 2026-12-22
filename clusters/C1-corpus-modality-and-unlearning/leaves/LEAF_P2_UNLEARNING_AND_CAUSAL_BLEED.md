# Bullion Leaf P2: Unlearning Bleed & Shuffled-Null Falsification (`PK-002`)

**Support Mask:** `[0, 1, 1, 0, 0, 0, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T2_LORA_SHUFFLED_NULL_W1011D`
Schindler (`2612.15723`, within `Qwen3.5`) reaches `16%–25%` synthetic LoRA transfer via two-world pooling (`4B->2B` passes world 5, `1/6` single-world, rank-`256` LoRA fails, `9.6 pp` seed gaps). Sealed live-silicon `W10-11D` (`att-f5c0a4fd`, cross-family extension `Qwen3.5-0.8B -> Llama-3-3B`) falsifies zero-shot cross-family teach-one-read-another: `taught_patch` NLL `6.2523` is `+0.0403` worse than `shuffled_null` (`6.2120`) and `+0.7107` worse than unpatched baseline (`5.5416`), despite looking `-0.3726` better than `pre_teach` (`6.6249`, `NG-REC-66`).

### Ridge `T3_UNLEARNING_DONOR_BLEED`
`W10-11D` records shallow-step mid-layer directional invariance `cos = 1.0000` (`shift rel_l2 = 1.4587`, though `donor_after_shallow_unlearn_nll` remained `0.0` without demonstrated donor forgetting). Inside `2612.18595` (TOFU-1B `65.0%` GradDiff / `~31%` NPO/IdkDPO), never-exposed `retain90` jumps `0% -> 14.0%` (`7/50`, `Ville M_50 = 2,681.59 > 20` vs `p_0 = 2%`, non-popping `18.59 < 20` vs `p_0 = 5%`), RWKU-GA/NPO bleeds `~13%` wrong-entity vs `5%` chance, `Zephyr_RMU/RMU_LAT` resist recovery, and cross-tokenizer repair breaks (`NG-REC-67`).

## Punched Holes

- `T1_CROSS_CORPUS_SCREENING` (`0`): routed to [Essay I](../essays/ESSAY_I_CROSS_CORPUS_AND_PRE_RLHF.md) and [P1](LEAF_P1_CROSS_CORPUS_AND_SELECTION.md).
- `T4_REASONING_QWEN3_AND_SIGNTEST` (`0`): routed to [Essay II](../essays/ESSAY_II_UNLEARNING_LORA_AND_REASONING.md) and [P3](LEAF_P3_REASONING_LORA_AND_MODALITY.md).
- `T5_AUDIO_RIDGE_AND_SSM_MARGINS` (`0`): routed to [Essay III](../essays/ESSAY_III_CROSS_MODAL_AND_SSM_MARGINS.md) and [P3](LEAF_P3_REASONING_LORA_AND_MODALITY.md).
- `T6_ATLAS_SCOPE_AND_00_GAP` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P1](LEAF_P1_CROSS_CORPUS_AND_SELECTION.md).
- `T7_M97_HOMONYMS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Conflicting-fact donor-vs-recipient ownership audits await `U2`.
