# Bullion Leaf P1: Cross-Corpus Screening & Scope Gaps (`PK-002`)

**Support Mask:** `[1, 0, 0, 0, 0, 1, 0]` (`2` Active Ridges, `5` Punched Holes) · **Source:** [RIDGE_HOLE_SUPPORT_MASK.json](RIDGE_HOLE_SUPPORT_MASK.json)

## Active Ridges

### Ridge `T1_CROSS_CORPUS_SCREENING`
Fung & Omidvar (`2612.12233`) align EN↔KO at `1.84%` passage overlap (`0.014%` Hangul in EN), hitting `37.9%` EN→KO and `34.6%` KO→EN vs `4.7%/2.9%` chance, yet sit `-16.0 pp` (HPLT) and `-17.8 pp` (Phi-2) below EN↔EN, condition on a `5.7%–6.6%` joint-recall screen, rely on one Korean model, and flip sign on Kanana–Apertus. Reid (*Symposion*) isolates pre-RLHF Greek/Chinese/Latin corpora (`2x` stronger genre coherence, `p = .0041`) yet shares Qwen3 across all three and loses `-0.154` reasoning when halving `<si>` (`NG-REC-65`).

### Ridge `T6_ATLAS_SCOPE_AND_00_GAP`
Cluster C1 exposes real limits in Atlas's `local-tangent-procrustes-hub` and `atlas-falsification-ledger`: Atlas evaluates shared-corpus English LLMs (`<= 35B`), leaves live cross-family logit steering unverified (`[00]`, `0/12` `lm_head`, `0/4` collars), drops OOD `91.0% -> 65.28%`, hits `7/12` on hybrid `Gemma-4 <-> Qwen3.5` (`SA3`), and records `WORLD_1_ALL_FALSE` (`0/6`, Brier `0.4717`).

## Punched Holes

- `T2_LORA_SHUFFLED_NULL_W1011D` (`0`): routed to [Essay II](../essays/ESSAY_II_UNLEARNING_LORA_AND_REASONING.md) and [P2](LEAF_P2_UNLEARNING_AND_CAUSAL_BLEED.md).
- `T3_UNLEARNING_DONOR_BLEED` (`0`): routed to [Essay II](../essays/ESSAY_II_UNLEARNING_LORA_AND_REASONING.md) and [P2](LEAF_P2_UNLEARNING_AND_CAUSAL_BLEED.md).
- `T4_REASONING_QWEN3_AND_SIGNTEST` (`0`): routed to [Essay II](../essays/ESSAY_II_UNLEARNING_LORA_AND_REASONING.md) and [P3](LEAF_P3_REASONING_LORA_AND_MODALITY.md).
- `T5_AUDIO_RIDGE_AND_SSM_MARGINS` (`0`): routed to [Essay III](../essays/ESSAY_III_CROSS_MODAL_AND_SSM_MARGINS.md) and [P3](LEAF_P3_REASONING_LORA_AND_MODALITY.md).
- `T7_M97_HOMONYMS_AND_GUTENBERG` (`0`): routed to [Essay IV](../essays/ESSAY_IV_MUTUAL_CRITIQUE_AND_JOINT_TESTS.md) and [P5](LEAF_P5_M97_GOVERNANCE_AND_GUTENBERG.md).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Unscreened cross-script and multi-architecture pre-RLHF tests await `U1`.
