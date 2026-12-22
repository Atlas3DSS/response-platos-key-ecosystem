# Essay III: Permanent Weight Imprinting, Attention Sinks & Atlas LTPH/QMB Collision (`PK-003`)

**Mirrors:** Vernij (*Plato's Imprint*), Ide et al. (*Weight Edits*), Palnitkar & Atlas LTPH/QMB · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (120 words)

Vernij (Plato's Imprint) and Ide et al. (Weight Edits) move beyond transient hidden-state patching into permanent cross-model weight updates, colliding directly with Atlas's quotient-manifold-bridges Wall 5 divergence (first positive K=2/3, K=12 +12.62598 Qwen / +3.62951 Llama) and local-tangent-procrustes-hub byte claims. Vernij diagnoses BOS-less position-0 rank-1 sinks and hits permanent Table 1 imprinting (m=100 Mistral-to-Qwen7B: 39% overall, 49.2% dark, 95% preservation; Fig. 4 online trajectory scale sweep 49.2%->86.0%), while Ide et al. port a 0.8B math fix zero-grad to 2B and 27B. Yet Ide's zero-grad rotation hurts 2B coding and fails cross-family, Atlas's 2.125 KB core excludes basis matrices, and W10-11G reveals a 7.59x PTQ KL cliff on Llama-3-3B.

---

## 1. Vernij's Three Single-Layer Breaks & Woodbury Weight Imprinting (`NG-REC-71`)

We warmly credit **Vernij (*Plato's Imprint*, `6` pp.)** for diagnosing three structural failures of naive single-layer *Plato's Key* patching: (1) factual readout spans multiple layers, (2) donor prompts leak subject prefixes, and (3) **BOS-less models suffer position-0 attention-sink rank-1 collapse** that destroys naive SVD bases. Separately distinguishing Vernij's two reported regimes is essential under `S=0`:
- **Permanent donor-free Woodbury MLP imprinting (p. `4` Table 1, `Mistral -> Qwen-7B`, `m = 100`):** overall **`39%`**, dark memories **`49.2%`**, absent facts **`20%`**, shuffled control **`10%`** overall, and **`95%`** general knowledge preservation after unplugging the donor.
- **Online trajectory scale sweep (p. `6` Fig. 4, NOT donor-off):** sweeps scale across `Qwen2.5-0.5B..32B <-> Mistral-7B` from `49.2% -> 86.0%` unseen-relation and `15.7% -> 29.7%` missed facts.

Permanent null-space edits therefore still leave `61%` of Table 1 overall facts unrecovered and warrant norm-matched permuted-donor + disjoint-prefix + protected-neighbor regression controls (paralleling `Palnitkar`'s `99.3%` vs `99.7%` blank-slot control and `Chamberlain`'s bidirectional retest, `U3`).

## 2. Ide et al.: Zero-Grad Portability Fails Cross-Family & Regresses Coding (`NG-REC-71`)

**Ide et al. (*Weight Edits*, `60` pp.)** demonstrate that zero-grad orthogonal rotation moves a `Qwen3.5-0.8B` math-loop fix to `2B` (`MATH-500` `67.7% -> 86.9%`) and `27B` (`34x` scale!). Crucially, they transparently report where zero-grad rotation breaks: it **degrades `2B` coding** and **fails cross-family**, forcing a fallback to `30`-step gradient training on next-token diffs (`61.0% -> 68.6%` in `95 s`, still `8.4 pp` behind 7B RL `77.0%`). Zero-grad rotation is therefore neither capability-isolated nor cross-family portable.

## 3. Direct Collision with Atlas `LTPH`, `QMB` & `W10-11G` Silicon Knees (`NG-REC-72`)

Auditing Atlas symmetrically against C2 exposes four concrete Atlas boundaries (`quotient-manifold-bridges@9f0de88b179d`, `evidence/pvft_five_classical_walls_knee_trace_01_results.json`):
1. **Byte-Budget Honesty:** Atlas's `2.125 KB` INT4 `k = 64` core (`141/144` author retrieval) **excludes both local basis matrices**, while live cross-family logit steering remains unverified (`[00]`) and blind `lm_head` passed `0/12`.
2. **Multi-Edit Instability (`Wall 5` vs Vernij/TransLatent):** While *TransLatent* pools `5` donors (`93.5%`) and Vernij stacks multi-layer Woodbury updates (`95%` preservation), Atlas `Wall 5` raw adapter sums turn positive at **`Qwen K = 2` (`+0.07489 nats`)** and **`Llama K = 3` (`+0.07265 nats`)**, escalating at **`K = 12`** to **`+12.62598 nats`** (`Qwen`, `erank = 11.807`) versus **`+3.62951 nats`** (`Llama`, `erank = 11.927`; convex `w_k <= 1` still crosses zero at `r >= 8`).
3. **Chart Tearing & Hybrid Drop:** Atlas `Wall 2` rank-4 subspace tear runs **`0.6250` at `N_k = 128` -> `0.2812` at `N_k = 512`**, `GH3` drops `91.0% -> 65.28%` OOD, and `SA3` drops to `7/12` on `Gemma-4 <-> Qwen3.5`.
4. **Architecture-Specific Quantization Knees (`W10-11G`, `att-f5c0a4fd`):** Under `3.000 bpw` WHT64+8-gon PTQ + 25% FFN-skip (`L5 Proof C`), `Qwen3.5-4B` stays clean (`KL = 0.2187`, mid-skip `+0.6006` vs early `+5.0296` = `8.37x` safer), whereas `DeepHermes-3-Llama-3-3B-Preview` hits a brutal PTQ cliff (`PPL 48.77 -> 266.06`, **`KL = 1.6602`**, `7.59x` worse!), proving smooth continuous geometry breaks asymmetrically under low-bit deployment (`U5`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Equal-serialized-byte (including bases) live decoding comparisons between *TransLatent*, Vernij imprinting, and Atlas LTPH await `U3` and `U4`.
