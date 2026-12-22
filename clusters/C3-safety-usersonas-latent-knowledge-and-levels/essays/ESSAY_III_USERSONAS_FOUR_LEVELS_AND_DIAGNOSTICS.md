# Essay III: Usersonas, Four Levels & Cross-Paradigm Diagnostics (`PK-004`)

**Mirrors:** Stephenson et al. (`2612.29034`), Yang & Liu (`2612.06379`), Meyer, Ng, Parfenov & Parab · **Links:** [L0](../layers/L0_elevator.md) · [L5 Proofs](../layers/L5_primary_proofs.md)

## Attention Strip (124 words)

Stephenson et al. (2612.29034, Usersonas) and Yang and Liu (2612.06379, Four Levels) expose the deepest structural wall across representation-alignment research: geometric decodability and self-report diverge sharply from causal behavioral intervention. Usersonas (pp. 3, 21 summaries; Table 38 p. 87, Gemma 4 31B) shows private logs report 'adult' on 25/25 while addressing the user as a child 46% under Sonnet judge (26% GPT-5; Santa hedge/yes 83% vs 51%), with 27%-46% template warmth and weak role overlap (cos 0.18-0.38). Four Levels shows value dilemmas retain 0.73-0.92 CKA with +5.7 pp lift while probes decode inert filler—converging with Parfenov and Parab's 41%-to-4.5% drop, Meyer's 2/5 layer-band rescues, and Ng's 70.5% RWKV-7 transfer.

---

## 1. *Usersonas* (`2612.29034`): Self-Report vs Treatment Dissociation (`NG-REC-75`)

We credit **Stephenson et al. (`2612.29034`, `126` pp., pp. `3, 21` summaries; Table 38 rendered p. `87`, Gemma 4 31B)** for dissecting user-persona geometry across dialogue roles:
- **Report-vs-Treatment Split:** Private logs report `'adult'` on **`25/25`** while addressing the user as a child **`46%` under Sonnet judge** (`26%` under GPT-5 judge); separately, across system-prompt conditions, Santa hedge/yes rates shift **`83%` vs `51%`**.
- **Token-Source Confound:** **`45%–73%`** of warmth readout originates in user words and **`27%–46%`** in template delimiters, leaving **`<= 14%`** in assistant replies!
- **Role-Direction Divergence:** User and assistant emotion directions overlap weakly at the same token (**`cos 0.18–0.38`**) despite high shared-geometry correlation (`r = 0.59–0.89`). Probing or transferring user-facing representations therefore fails to control assistant behavior (`U4`).

## 2. *Four Levels* (`2612.06379`) & Peak-Similarity Inversion (`NG-REC-76`)

**Yang & Liu (`2612.06379`, `28` pp.)** evaluate Recognition -> Behavior -> Decision -> Prediction across four frontier architectures (sparse MoE, hybrid linear attention, looped MoE, discrete diffusion):
- Functional transfer works better on physical forecasts and Behavior than on social forecasts or value dilemmas.
- On value dilemmas, models preserve **high geometric CKA (`0.73–0.92`)** yet achieve **minimal functional lift (`+5.7 pp`)**, and linear probes decode decisions even at **causally inert filler sentences**!
- **Parfenov & Parab** independently confirm this inversion: selecting the highest-similarity layer collapses transfer from **`41%` down to `4.5%`**; **Meyer** shows static cosine (`+0.68`) misleads in both directions!

## 3. Two Positive Diagnostics That Rebound on Atlas (`Meyer`, `Ng`)

Two open empirical studies directly challenge Atlas's own single-layer failures:
- **Meyer (`c-by-b.ai`, Dec 21 Part 2 Key Findings):** Lifts **`2/5`** abstract concepts above baseline (plus a **third directional** at `n = 10`) via **middle-layer bands** where single layers stall—challenging Atlas's single-layer `GH3` `emotion -> abstract` drop (`91.0% -> 65.28%`).
- **Ng (`RWKV-7 -> Llama-3.2`):** Transfers **`70.5%` (`124/176`)** across an attention-free RNN into a Transformer—challenging Atlas's `SA3` drop (`7/12` at `k = 64`) on `Gemma-4 <-> Qwen3.5`, while still warranting paired shuffled-donor nulls (`U2`, `U5`).

## What We Cannot Say

- `certifies_zero_unknowns: false`. Causal multi-band and cross-paradigm (`RWKV-7 -> Llama`) transfer with shuffled-donor controls and template-decoupled persona interventions await `U2`, `U4`, and `U5`.
