# Essay II: Unlearning Donor Bleed, LoRA Shuffled Nulls & Reasoning Cliffs (`PK-002`)

**Mirrors:** Schindler (`2612.15723`), Catalan (`2612.18595`, `2612.22508`) & `W10-11D` · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (110 words)

Schindler (2612.15723) and Catalan (2612.18595, 2612.22508) push Plato's Key into synthetic LoRA fact localization, machine-unlearning auditing, and VLM-to-blind-LLM vision transfer. Our audit and sealed W10-11D V100-PCIE run (att-f5c0a4fd) split these claims sharply: W10-11D records mid-layer directional invariance (cos = 1.0000, though donor post-unlearn NLL stays 0.0 without demonstrated forgetting), while falsifying a cross-family extension of Schindler against a shuffled null (6.2523 vs 6.2120 NLL). Inside Catalan's papers, never-exposed retain90 jumps 0% to 14.0% (donor bleed, Ville M_50 = 2,681.59 > 20 vs 2%), Qwen3-8B reasoning collapses to 1.7%, and marginal visual shift (23 to 25/59) gives paired sign-test p >= 0.50.

---

## 1. Synthetic LoRA Localization & Live `W10-11D` Cross-Family Shuffled-Null Test (`NG-REC-66`)

Schindler (`2612.15723`, `23` pp.) asks a clean causal question within `Qwen3.5`: do verdict-only LoRA judges encode synthetic facts at entity tokens (`15%–37%` Top-1/32 vs `3%–9%` scrambled) and transfer them linearly (`16%–25%` vs `<= 10%` controls)? Inside the PDF (p. `7`), preregistration passes narrowly via two-world pooling (`4B -> 2B` also passes world `5`; `1/6` single-world pass), rank-`256` LoRA failed to learn, and seed gaps hit `9.6 pp`.

Our sealed live-silicon **`W10-11D`** cross-family extension (`Tesla V100-PCIE-32GB`, `Qwen3.5-0.8B -> DeepHermes-3-Llama-3-3B-Preview`, `att-f5c0a4fd`, `L5 Proof A`) exposes the decisive shuffled-null trap:
- Unpatched recipient NLL = `5.5416`; `pre_teach_patch` = `6.6249`; `taught_patch` = `6.2523`; **`shuffled_null` = `6.2120`**.
- Compared only against `pre_teach_patch`, `taught_patch` appears **`-0.3726` NLL better**, yet compared against `shuffled_null` it is **`+0.0403` NLL WORSE** (and `+0.7107` worse than unpatched baseline)!

## 2. Unlearning *PK-Audit* (`2612.18595`): TOFU-1B Recovery vs Donor Bleed (`NG-REC-67`)

Catalan's *PK-Audit* (`5` pp.) reports `65.0%` recovery on GradDiff (1L) and `~31%` on NPO/IdkDPO (3L) on **TOFU-1B** (alongside separate WMDP and RWKU benchmarks). Our `W10-11D` run measures donor mid-layer directional invariance (`cos = 1.0000`, shift `rel_l2 = 1.4587`), while honestly noting `donor_after_shallow_unlearn_nll` remained `0.0` (no demonstrated behavioral forgetting on the donor).

However, Fisher (1922) identifiability exposes a critical false-positive hazard inside `2612.18595`'s own numbers:
- On `50` memory-dependent TOFU items, **`retain90`**—a control model that **never saw the forget set**—jumps from `0%` to **`14.0%` (`7/50`)** under donor patching (while `44%` GradDiff sits only `4 pp` above `40%` random-rotation GradDiff on that subset), and `RWKU-GA/NPO` bleeds `~13%` wrong-entity answers vs `5%` chance.
- Our exact Ville e-process (`L5 Proof C`) pops `H_0: p <= 2%` decisively (`M_50 = 2,681.59 > 20`; non-popping `18.59 < 20` vs `p_0 = 5%`). Coupled with `Zephyr_RMU/RMU_LAT` resistance and broken cross-tokenizer multi-token repair, donor recovery alone cannot certify retained recipient memory (`U2`).

## 3. *Borrowing Eyes* (`2612.22508`): Sign-Test `p >= 0.50` & Reasoning-Model Collapse (`NG-REC-66`)

Catalan (`5` pp.) impressively transfers VLM visual state into blind `Gemma-2-9B-it` at `39.0%` Top-1@50 (`23/59`, `42.4%` = `25/59` with visual shift) using an 825-fact text map. Yet three hard boundaries apply: (1) p. `3` reports marginals only, so `23 -> 25/59` yields exact two-sided paired sign-test **`p >= 0.50`** (`0.50` best-case `n_- = 0`, `L5 Proof B`), leaving the visual-shift gain statistically unresolved; (2) `Llama-3.1-8B-Inst` (`30.5%`) swept layers on the test set; and (3) **reasoning-tuned `Qwen3-8B` completely fails transfer (`1.7%` even on text, `cos 0.33` vs `81.4%` self-swap!)**, echoing Atlas's `SA3` hybrid collapse (`U3`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Conflicting-fact donor-vs-recipient ownership audits and reasoning-model multi-chart rescues remain unexecuted until `U2` and `U3` run.
