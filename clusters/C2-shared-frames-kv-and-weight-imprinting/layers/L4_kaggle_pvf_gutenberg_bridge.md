# L4: Kaggle T13/T14 PVF & Gutenberg Press Bridge (`PK-003`)

**Slide:** [L3 Conflict Board](L3_adversarial_conflict_board.md) <- `L4` -> [L5 Primary Proofs](L5_primary_proofs.md)

## Attention Strip (80 words)

This bridge translates Cluster C2's unified-frame, KV-swarm, weight-imprinting, and Atlas LTPH/QMB collision into deterministic zero-LLM-judge witnesses and a five-rule practitioner card. Specimen A verifies exact Gower (1975) orthogonal gauge invariance (why 478/507 shared SAE features coexist with 0.06 neuron cosine), Wang's exact identity-reference factorization (X^T I)(I^T Y) = X^T Y, and exact W10-11E/F/G silicon ratios; Specimen B locks an anytime Ville e-process for testing whether KV transport beats a 16-copied-words text baseline.

---

## 1. Worked Exact-Rational Kaggle T13/T14 Pencil Specimen

### Specimen A (`T13` Exact Algebraic Gauge Invariance & Identity-Hub Factorization)
- **A1 (Gower 1975 Gauge Superposition Identity, `2612.09098`, `NG-REC-69`):** Let `X_i, X_j` be aligned via `R_i, R_j in O(d)` and let `Q in O(d)` be any orthogonal basis rotation (`Q^T Q = I_d`). Because the Frobenius norm is orthogonally invariant, `norm_F((X_i R_i - X_j R_j) Q) = norm_F(X_i R_i - X_j R_j)` identically—and for a **Haar-random** orthogonal rotation `Q ~ Haar(O(d))`, coordinate-axis alignment satisfies exact `E[Q_{ii}] = 0` (`E[|Q_{ii}|] = O(1/sqrt(d))`), providing a direct mathematical parallel for `TransLatent`'s `478/507` shared SAE features on `6` core models (`15` pairs) alongside **`0.06` median matched-neuron write cosine** (p. `9`)!
- **A2 (Claire Wang Model-Free Identity-Hub Cross-Covariance Reduction, `NG-REC-69`):** For shared-fact matrices `X, Y` projected against an empty identity reference `I`, the raw cross-covariance factors identically as **`(X^T I)(I^T Y) = X^T Y`** (a cross-covariance identity rather than fitted-map equivalence for arbitrary nonlinear/regularized maps), explaining structurally why Wang's empirical model-free identity hub retains **`94.8%`** on shared facts with **no hub model at all** before collapsing to `~7%` on disjoint facts!
- **A3 (Sealed `W10-11E/G` Silicon Ratios, `att-f5c0a4fd`):**
  - `W10-11E` RoPE+GQA (`1024 -> 512`): global `K` `rel_l2` degrades `1.0576 -> 1.2315` (`+16.44%`, `cos 0.6204 -> 0.5218`), whereas local `k = 20` cuts `rel_l2` by **`-21.04%`** same-pos (`0.8351`) and **`-30.65%`** RoPE-shifted (`0.8540`), while shifted `top1` drops `0.1667 -> 0.0833` on `K` and `0.0833 -> 0.0000` on `V`.
  - `W10-11G` `3.000 bpw` WHT64+8-gon PTQ: `Llama-3-3B` `KL = 1.66017` is **`7.5904x`** worse than `Qwen3.5-4B` `KL = 0.21872`, and `Qwen3.5-4B` early 25% FFN skip (`+5.0296` NLL) is **`8.3743x`** harsher than mid-layer skip (`+0.6006`).

### Specimen B (`T14` Anytime Ville E-Process Popper for KV-Over-16-Words Lift, `2612.08683`)
- **Hypothesis:** Across `t = 1, 2, ...` paired evaluation blocks (HotpotQA, MBPP-gen, HumanEval, GSM8K), let `Z_t in {0, 1}` indicate whether Words-Before-KV strictly beats the exact same `16` copied words alone. Under null `H_0: P(Z_t = 1 | F_{t-1}) <= 1/2`, `E_t = 1 + (1/2)(2 Z_t - 1) in {1/2, 3/2}`:
  - `8` consecutive block wins give exact **`M_8 = (3/2)^8 = 6,561/256 = 25.6289 > 20`** (`M_7 = 17.0859 < 20`). Conversely, any claimed KV speedup without passing `M_t >= 20` over the `16`-word text baseline fails `U2` (`NG-REC-70`).

## 2. Gutenberg Press Fat-Middle Practitioner Decision Card

For engineers designing multi-model hubs, KV translators, or weight-imprint pipelines:

1. **Always run a model-free identity-reference null on any shared hub.** If an empty `I` reference matches your hub on shared facts (`94.8%`), your test is measuring calibration overlap, not universal geometry (`NG-REC-69`).
2. **Always benchmark KV-cache transfer against copying the same 16–32 plain-text tokens.** On reasoning tasks (HotpotQA, HumanEval, GSM8K), short plain text already ties learned KV translators (`NG-REC-70`).
3. **Never ship single-layer patching on BOS-less models or cross-GQA/RoPE pairs without sink and phase diagnostics.** Position-0 sinks and RoPE shifts break global Procrustes (`rel_l2 = 1.2315`, `NG-REC-70`, `NG-REC-71`).
4. **Always run protected-neighbor capability regressions on weight imprints.** Zero-grad math rotations can silently break coding (`Ide et al.`), and raw adapter sums diverge (`Wall 5`: first positive `K=2/3`, `K=12` `+12.62598` Qwen / `+3.62951` Llama, `NG-REC-71`, `NG-REC-72`).
5. **Account for basis matrices AND quantization cliffs in byte budgets.** Quote full serialized bytes (core + bases) and audit `3`-bpw PTQ per architecture (`W10-11G`: `7.59x` KL swing, `NG-REC-72`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Worked algebraic specimens and `W10-11E/F/G` ratios verify exact math and existing V100 telemetry only; `U1-U5` await Stage-0 execution.
