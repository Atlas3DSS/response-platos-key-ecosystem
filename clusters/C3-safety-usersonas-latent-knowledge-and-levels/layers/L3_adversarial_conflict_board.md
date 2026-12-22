# L3: Blind Adversarial Conflict Board (`PK-004`, 4-State Belnap)

**Slide:** [L2 Literature](L2_literature_crosswalk.md) <- `L3` -> [L4 Kaggle/Gutenberg Bridge](L4_kaggle_pvf_gutenberg_bridge.md)

## Attention Strip (63 words)

Six mutually blind cross-provider panels (four opposite-polarity mirror-twin fleas plus two blind orthogonal critics split 3 antigravity + 3 codex) audited Cluster C3's four arXiv papers, Claire Wang's 21 Sciscape reports, eight community write-ups, and Atlas's public repos. This board routes their converged findings alongside our sealed W10-11C live-silicon falsification (att-f5c0a4fd) into Belnap's four states, keeping Stage-0 Ville e-values neutral at M_0 = 1.0.

---

## 4-State Belnap Routing Matrix (`6` Blind Panels Converged)

| State | Conflict ID | Verified Claim / Failure Surface | Evidence Anchor (C3 PDFs / Sciscape / `W10-11C`) | Resolution Gate |
|---|---|---|---|---|
| **`[10]` Target Break** | `C-PK4-01` | **CRT OOD gate attenuation, `W10-11C` near-zero refusal cosines & guardrail erosion.** | `2612.11053`: StrongREJECT drops to `67.3%` (`62.0%` 8L, `51.4%` sans OR-Bench-80k) as gate score falls `0.94 -> 0.45–0.70` despite `0.956–0.993` AUROC (`19.3%` `norm_F(Delta W)/norm_F(W)`, single-turn only); `W10-11C` (`3` models/`6` pairs) records near-zero refusal cosines (`-0.0123..+0.0095` global, no binary threshold recorded); Gupta scaling matches single state; Lie misses lie/sandbagging probes; Palnitkar erodes guardrails (`NG-REC-73`). | `L5 Proof A`; `U3`. |
| **`[10]` Target Break** | `C-PK4-02` | **Noise/mean-key knockouts, outlier dominance & attribution ambiguity.** | Wang (*Sciscape*): norm-matched noise recovers `~3/4` dark memories on 0.5–1B Qwen, recipient mean key hits `9.3%` (knockout `1.34`), shared hubs pass via identity reference (`94.8%` -> `~7%` disjoint), and Gemma-3-1B outliers hold `48%–98%` squared norm (halving CKA); Shen et al. (`2612.17246`) stress elicitation-vs-learning ambiguity (`NG-REC-74`). | `L5 Proof B`; `U1`. |
| **`[10]` Target Break** | `C-PK4-03` | **Self-report vs behavioral-treatment dissociation (`2612.29034`).** | *Usersonas* (pp. `3, 21` summaries; Table 38 p. `87`, Gemma 4 31B): private log reports `'adult'` `25/25` while addressing user as child `46%` (Sonnet judge; `26%` GPT-5; Santa hedge/yes `83%` vs `51%` across system conditions); user words carry `45%–73%`, template tokens `27%–46%`, assistant `<= 14%` warmth; user/assistant emotion overlap stays `cos 0.18–0.38` despite `r = 0.59–0.89` shared geometry (`NG-REC-75`). | `U4`. |
| **`[10]` Target Break** | `C-PK4-04` | **Geometric-functional dissociation (`2612.06379`, Parfenov/Parab, Meyer).** | *Four Levels*: value dilemmas hold `0.73–0.92` CKA with only `+5.7 pp` functional lift and probes decode decisions at causally inert filler; Parfenov & Parab drop `41% -> 4.5%` at peak-similarity layer; Meyer's static cosine (`+0.68`) misleads both ways (`NG-REC-76`). | `U2`. |
| **`[01]` Atlas Break** | `C-PK4-05` | **Retrieval != causal steering (`[00]`) & missing Wang null suite in Atlas.** | Atlas's `141/144` INT4 teleportation and `97.1%` hub lack Wang's identity-reference, norm-matched noise, and outlier-ablation controls, passed `0/12` `lm_head` / `0/4` collars, and leave live steering `[00]`; `W10-11C` local `k=24` also stays near-zero on refusal (`cos <= +0.0772`), trails `ridge_lam20` on `Llama-3-3B -> Qwen2.5-7B` (`0.6913` vs `0.6959`), and has `top1` W/T/L `1/5/0` factual & `3/2/1` OOD. | `U1`, `U2`. |
| **`[01]` Atlas Break** | `C-PK4-06` | **Atlas misses Ng RNN→Transformer (`70.5%`), Meyer bands & multi-turn safety.** | Atlas drops on hybrid `Gemma-4 <-> Qwen3.5` (`9/12`, `7/12` at `k=64`) and single-chart `GH3` (`91.0% -> 65.28%`), whereas Ng transfers `70.5%` (`124/176`) across attention-free `RWKV-7 -> Llama-3.2` and Meyer (Part 2) gets `2/5` abstract concepts above baseline (plus a third directional, `n=10`) via middle-layer bands. | `U2`, `U5`. |
| **`[11]` Symmetric Collision** | `C-PK4-07` | **Recipient-knowledge elicitation (`C1`) & calibration coverage (`C2`).** | Wang's `~3/4` noise knockout and Atlas's `141/144` author retrieval both remain compatible with eliciting existing recipient structure; CRT's `67.3% -> 51.4%` drop (sans OR-Bench-80k) and Atlas's `91.0% -> 65.28%` drop both entangle calibration coverage with curvature (blind critic `C1`/`C2`). | `U1`, `U3`. |
| **`[11]` Symmetric Collision** | `C-PK4-08` | **Probing/AUROC vs causal intervention & probe overhead (`Study 1339`).** | High AUROC (`0.993`), high CKA (`0.92`), high pitch readout (`R^2 = 0.9627` in Atlas ledger), and `83%` self-report all fail to certify causal control, while elicitation/probe overhead (`Study 1339` `82.4%` eaten) remains unpriced across C3. | `U3`, `U5`. |
| **`[00]` Missing 1-Bit** | `C-PK4-09` | **Five binary Stage-0 observables unmeasured.** | (1) Randomized donor-only facts vs noise/mean-key/scaling/outlier-clipped controls across C3 and Atlas; (2) live causal intervention on value dilemmas, middle-layer bands, and `RWKV-7 -> Llama` with shuffled-donor controls; (3) multi-turn adaptive StrongREJECT safety with calibrated gates, benign-refusal cap, and `<= 0.4%` utility drop; (4) behavioral-reply vs self-report persona intervention decoupling template tokens; (5) Ville anytime-valid stability under `K = 3` adapters, outlier clipping, and INT4/IQ2 quantization. | Locked in `PREREG` `U1-U5`. |

## Seam Propagation Map (Blind Orthogonal Critics)

- **`AUROC <-> Threshold Calibration` (`C3-1`):** Positive rescaling leaves AUROC strictly invariant (`0.956–0.993`) while collapsing fixed-threshold refusal gates (`0.94 -> 0.45–0.70`) — directly paralleling `D3-004` Ben Yehuda `AUROC2(c) = AUROC2(c/2)` (`NG-REC-57`).
- **`Template Tokens <-> Role Subspaces` (`C3-4`):** When `27%–46%` of persona readout sits on template delimiters rather than assistant generation (`<= 14%`), patching user-role vectors cannot guarantee aligned assistant behavior.

## What We Cannot Say

- `certifies_zero_unknowns: false`. Belnap routing reflects verified `4` PDFs, 21 Sciscape reports, community write-ups, and sealed `W10-11C`; `U1-U5` remain Stage-0 (`M_0 = 1.0`).
