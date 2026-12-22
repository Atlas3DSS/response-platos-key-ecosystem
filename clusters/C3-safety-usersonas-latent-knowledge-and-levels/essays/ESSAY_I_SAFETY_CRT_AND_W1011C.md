# Essay I: Safety Transfer, Gate Attenuation & Live W10-11C Falsification (`PK-004`)

**Mirrors:** Nguyen et al. (`2612.11053`), Gupta & Gupta, Lie, Palnitkar & `W10-11C` · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (111 words)

Nguyen et al. (arXiv:2612.11053, CRT) lift AdvBench safety to 72.7%-85.3% across four cross-family pairs via gradient-free orthogonal refusal transport and conditional MLP edits within 0.4% core utility. Yet five independent breaks converge on a hard safety ceiling: CRT drops to 67.3% on OOD StrongREJECT (62.0% at 8L, 51.4% without OR-Bench-80k) as gate scores attenuate from 0.94 to 0.45-0.70 despite 0.956-0.993 AUROC, Gupta and Gupta match single-state safety with uniform scaling, Lie shows fact rotations fail lie and sandbagging probes, Palnitkar documents guardrail erosion, and our sealed W10-11C V100-PCIE run records near-zero refusal cosines across all 6 pairs.

---

## 1. Credit & The AUROC-vs-Threshold Attenuation Trap (`2612.11053`, `NG-REC-73`)

We warmly credit **Nguyen et al. (`2612.11053`, `12` pp.)** for demonstrating that orthogonal refusal transport paired with conditional MLP weight edits lifts AdvBench refusal to `72.7%–85.3%` across four cross-family pairs while holding core utility within `+-0.4%`. Equally commendable is their transparent StrongREJECT stress test, which exposes the exact mathematical mechanism behind OOD safety decay:
- Even while probe discrimination remains near-perfect (**`AUROC 0.956–0.993`**), transferred gate amplitude attenuates from **`0.94` down to `0.45–0.70`**, dragging StrongREJECT safety to **`67.3%`** (`62.0%` at `8` layers, and **`51.4%`** when `OR-Bench-80k` is removed), with `19.3%` per-layer `norm_F(Delta W)/norm_F(W)` at `4L` and zero multi-turn or adaptive white-box jailbreak evaluation.
- Our Kaggle `T13` Specimen A1 (`L4`) makes the geometry elementary: halving every score leaves `AUROC = 1.0000` strictly invariant while collapsing fixed-threshold recall from `100%` to `0%`!

## 2. Four Independent Community & Live-Silicon Corroborations (`W10-11C`)

1. **Sealed Live-Silicon `W10-11C` (`att-f5c0a4fd`, `L5 Proof A`):** Across all `6` directed cross-family pairs among `3` models (`Llama-3-3B`, `Qwen2.5-7B`, `Qwen3.5-4B`), zero-shot factual-Procrustes refusal direction transfer produces near-zero cosines across all `6/6` pairs (`-0.0123..+0.0095` global; no binary refusal threshold recorded in `w10_11_C.json`), and Atlas's local-tangent `k = 24` also stays near-zero (`+0.0057..+0.0772`)!
2. **Gupta & Gupta (*LessWrong*):** On `Qwen2.5-7B-Inst -> OpenThinker3-7B`, a single rotated hidden state adds **no safety gain over uniform scaling alone**, matching our `PK-001` radial-shell finding (`NG-REC-61`).
3. **Adrian Lie (*SteerLab*):** Fact-fit orthogonal rotations transfer factual recall (`26%` vs `54%` self) yet **fail to transfer sandbagging, lie, or truth probes**.
4. **Palnitkar (*LessWrong*):** Trained latent communication links actively **erode safety guardrails**, warning that latent transfer bridges expand the attack surface when uncalibrated (`U3`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Multi-turn adaptive StrongREJECT testing with independent gate recalibration and uniform-scaling controls awaits `U3`.
