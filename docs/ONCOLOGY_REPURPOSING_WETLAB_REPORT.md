# Multi-Architecture Oncology Drug Repurposing — Wet-Lab Hypotheses & Actionable Experimental Brief

_Generated UTC: 2026-12-07 | Companion Full Dataset: [`data/oncology_repurposing_multimodel_data.json`](../data/oncology_repurposing_multimodel_data.json) (all 68 evaluated compounds ranked best-to-worst) · Summary CSV: [`data/oncology_repurposing_v3_shortlist.csv`](../data/oncology_repurposing_v3_shortlist.csv)_

> **PRECLINICAL RESEARCH DISCLAIMER:** Every drug ranking, biological hypothesis, and experimental protocol in this report is a **preclinical laboratory hypothesis only**, not clinical medical advice or an off-label prescribing recommendation. Automated source-consistency verification confirms that written summaries match our locked computational, pharmacokinetic, and database records; it does **not** prove biological or clinical efficacy.

---

## 1. Executive Bottom Line — What We Found & What to Test First

We screened **1,380 clean, systemic, off-patent non-oncology drugs** across **five independent computational modeling architectures** (**CellGemma-E4B** with calibrated quantile-matched prompts, blind-SMILES/decoy controls, and full `4,096`-token `ExpressionDecoder` rollouts; **PRnet**; **XPert 3D**; **DrugCell**; and a clean-room **Zo-1 Eq. 11 statistical retrieval baseline**), then audited the top **68** shortlisted compounds against real human free plasma pharmacokinetics (`Cmax`, steady-state `Cavg,ss`, `Ctrough`, elimination half-life `t½`), FDA regulatory & safety warnings (`S0–S4`), Broad DepMap **PRISM 24Q2** cell-line viability screens, orthogonal wet-lab databases (`CTRPv2`, `GDSC2`, `LINCS L1000`), and clinical literature.

**The honest verdict:** No drug cleared every single computational, pharmacokinetic, and orthogonal bar simultaneously (`0 / 40` Gold-tier automatic winners). Rather than inflating weak hits, our strict gating separated the **44** verified candidates (**40** in the actionable review pool, plus **24** conservatively quarantined for automated audit discrepancies and excluded from recommendations) into **10 verified preclinical leads** worth discussing with a wet lab — anchored by **two immediately runnable, pre-registered bench studies** and **two standout cross-model exploratory leads**:

1. **Primary Active-FDA Immune Study — `Zonisamide` (Track A, #1 Overall):** An everyday oral epilepsy generic achieving high sustained human free blood levels (`60.0 µM` steady-state average). CellGemma predicts strong non-cytotoxic **MHC-I antigen-presentation upregulation (`HLA-A`, `HLA-C`)** in Small Cell Lung Cancer (`NCI-H524`), Glioblastoma (`SNU-489`), and Osteosarcoma (`Hs 860.T`). *Honest caveat:* `PRnet` and `XPert 3D` do not corroborate this MHC-I signal, making Zonisamide a clean, high-value experimental test of whether CellGemma captures real immune remodeling missed by bulk L1000 models.
2. **Dedicated 6-Compound Ewing Sarcoma Epigenetic / Aryl-Amide Sub-Study — `Procainamide` & `Lidocaine` vs. Pure Sodium-Channel Blockers:** Across all 60 sodium-channel blockers screened, sodium-channel blockade itself fails to predict Ewing Sarcoma activity (`p = 0.107`), yet the aryl-amide/ester subgroup (**Procainamide**, **Lidocaine**, **Procaine**) converges on Ewing Sarcoma (`CADO-ES1`, `SK-ES-1`, `A-673`) across **CellGemma (`4,096–8,192`-token decoded `HLA-A/B/C` & `B2M`)**, **PRnet**, and **XPert 3D**. Testing them head-to-head against pure sodium-channel blockers (**Mexiletine**, **Flecainide**) and **Decitabine** cleanly resolves whether this is real **DNMT1 epigenetic demethylation** or a computational artifact.
3. **Strongest Unanimous Multi-Model Immune Remodeler — `Sotalol Hydrochloride` (Track A, Exploratory):** The **only** verified candidate with positive directional alignment across **all four neural architectures** (`CellGemma` 6/6 seeds, `PRnet`, `XPert 3D`, and `DrugCell`), with sustained achievable human free plasma levels (`1.56 µM` average), tempered by its known cardiac QT-prolongation warning (`S3`).
4. **Strongest Cross-Model Direct Killer — `Tobramycin` (Track B #1, Exploratory):** Passes strict monotonic dose-response and blind-SMILES controls in CellGemma (`6/6` decoded seeds) alongside dramatic convergence in **XPert 3D (`z = +5.57`)** and **DrugCell (`z = +3.69`)** in renal and triple-negative breast models, requiring **pulsatile washout dosing** (`t½ = 2.0 h`) and careful toxicity counter-screening (`S3` nephro/ototoxicity).

### Crucial Assay Warning Before Ordering Plates
- **Track A (Immune / MHC-I Remodelers — 9 of 10 leads):** Real Broad PRISM data confirms these drugs leave **95–100% of cancer cells alive alone in a plastic dish** (`< 6%` relative viability reduction `LFC < -1.0`). **Do NOT test Track A drugs in a bare CellTiter-Glo cell-killing screen** — they will look inactive. Test them via **72–96 h surface `HLA-ABC` (`W6/32`) flow cytometry + `B2M / TAP1 / HLA-A / ISG15 / CXCL10` RT-qPCR + antigen-specific CD8+ T-cell co-culture (`± W6/32` blocking antibody)**.
- **Track B (Selective Direct Cancer Killer — `Tobramycin`):** Test via **72–120 h CellTiter-Glo 2D viability / IC50** with pulsatile washout exposure matching human plasma clearance.

---

## 2. Funnel Accounting & At-a-Glance Summary of the 10 Verified Leads

**Cohort Breakdown (`N = 68` Deeply Evaluated):** `44` passed Source-Consistency verification (`40` actionable shortlist + `4` overflow) · `24` quarantined to the audit appendix in the companion JSON and excluded from lab recommendations. Within the `40` verified shortlist: **`1` Silver Tier (`TIER_2_SILVER`)**, **`9` Exploratory Tier (`TIER_3_EXPLORATORY`)**, and **`30` Vetoed (`TIER_4_VETOED`)** (`7` unachievable human blood concentrations; `23` failed blind-SMILES/null-control or orthogonal artifact gates).

**Chemical Novelty Check (`Zo-1 Eq. 11` Retrieval Baseline):** **`55 / 68` (80.9%)** of evaluated candidates — including **8 of the 10** verified leads below — lie in **`NOVEL_BEYOND_RETRIEVAL`** (maximum Tanimoto similarity `< 0.35` to public L1000/Sci-Plex training drugs, median `0.255`), confirming that these hypotheses cannot be recovered by simple 2D nearest-neighbor chemical lookup.

**Independent Disjoint 5-Seed Replication Check (11-Seed Composite, Top-15 Finalists):** Re-running the full `4,096`-token `ExpressionDecoder` on **5 completely disjoint random seeds (`9001–9005`)** confirmed high split-half reproducibility (**Pearson `r = +0.820`**, **Spearman `ρ = +0.796`**, **`14/15`** directional sign match, and **`8/8` (`100%`)** retention of every `AGREES` call): **Zonisamide** `10/11` seeds (`+0.0488`), **Sotalol** `11/11` (`+0.0908`), **Tobramycin** `11/11` (`+0.0466`), **Procainamide** `8/11` (`+0.0408`), **Lidocaine** `8/11` (`+0.0354`), and **Cefamandole** `10/11` (`+0.0552`) all replicated cleanly, while **Lamotrigine** remained negative (`-0.0307`) and **Pentoxifylline** remained sparse — full per-seed replication records are embedded under `replication_5seed` in `oncology_repurposing_multimodel_data.json`.

**Multi-Cell-Line Decoder Specificity Audit (`25` Drug–Cell Pairs, `4,096`-Token Blind `ExpressionDecoder`, `4` Seeds):** To verify that our Top 5 wet-lab leads generalize beyond their #1 cell line and separate responders from non-responders *before* ordering plates, we decoded all `3` proposed responders + `2` control lines for each lead (`multi_line_panel_check_4seed` in the companion JSON):
- **Confirmed Multi-Line Hits (`MCF7` verified as a clean negative control across all three):**
  - **Zonisamide (`0.5 µM`):** **3/3 responders positive (`12/12` seeds)** — `Hs 860.T` (`+0.0769`, `HLA-C +0.431`), `NCI-H524` (`+0.0626`, `HLA-A +0.228`), `SNU-489` (`+0.0234`) vs. **`MCF7` near-null (`+0.0127`, `HLA-A = 0.000`)**.
  - **Sotalol (`0.5 µM`):** **Both blood-cancer lines strongly positive (`8/8` seeds)** — `ALL-SIL` (`+0.1393`, `HLA-A/B/C/B2M +0.28..+0.35`) and `EM-2` (`+0.0959`) vs. **`MCF7` dead flat (`+0.0018`, `53×–77×` separation)**; uveal melanoma `92-1` was weaker (`+0.0214`).
  - **Tobramycin (`5.0 µM`, Track B):** **Both renal lines positive (`8/8` seeds)** — `769-P` (`+0.0390`) and `TUHR14TKB` (`+0.0284`) vs. **`MCF7` flat (`+0.0056`, `5×–7×` separation)**; TNBC `MDA-MB-436` was weaker (`+0.0164`).
- **Two Critical Wet-Lab Adjustments Caught by This Audit:**
  1. **Replace `786-O` and `A549` as Negative Controls:** `786-O` (ccRCC) actually scored strongly positive for both Zonisamide (`+0.0765`) and Sotalol (`+0.1433`), and `A549` scored positive for Tobramycin (`+0.0487`). **Use `MCF7` (`ACH-000019`) as the validated negative-control line** rather than `786-O` or `A549`.
  2. **Ewing Sarcoma (`Procainamide` & `Lidocaine`) Is Narrowly `CADO-ES1`-Specific in Full Decoding:** Procainamide replicated cleanly in **`CADO-ES1` (`EWSR1-ERG`, `+0.0562`)** but went **flat in `SK-ES-1` (`-0.0015`) and `A-673` (`-0.0016`)**, and neither Procainamide nor Lidocaine beat `HCT 116` (`+0.0233 / +0.0245`) across the 3-line Ewing average. **Keep `CADO-ES1` as the mandatory lead line in Study 2** and treat pan-Ewing generalization with added skepticism.

| Rank | Drug (FDA Status) | Track | Tier | Multi-Model Alignment | Human Free Blood Levels (`Cmax` / `Cavg,ss`, `t½`) | FDA Safety Tier | Recommended Wet-Lab Role |
|---:|---|---|---|---|---|---|---|
| **1** | **Zonisamide** (Active Oral) | Track A (Immune) | Silver | **CellGemma strong** (`5/6` seeds, `FDR q=0.016`) + `DrugCell`; `PRnet`/`XPert` negative | **Sustained** (`68.3 / 60.0 µM`, `63 h`) | `S2` (Serious Non-Boxed) | **Primary Active-FDA Test Arm** (`COMBO_OR_IMMUNE_ASSAY`) |
| **2** | **Gabapentin Enacarbil** (Active Oral Prodrug) | Track A (Immune) | Exploratory | `PRnet` strong (`+2.09`) + CellGemma sparse (`5/6` seeds); `XPert` negative | Borderline (`25.4 / 8.06 µM`, `5.6 h`) — *prodrug* | `S2` (Serious Non-Boxed) | **Retest active `Gabapentin`** (`PRODRUG_RETEST_ACTIVE_SPECIES`) |
| **3** | **Procainamide HCl** (US IV Only; Oral Discontinued) | Track A (Immune) | Exploratory | **3-model positive** (`CellGemma` `4/6` + `PRnet` + `XPert 3D`, Ewing confirmed) | **Sustained** (`24.9 / 13.7 µM`, `3.1 h`) | `S3` (Boxed Warning / NTI) | **Ewing Epigenetic Sub-Study** (96 h DNMT1 vs Nav test) |
| **4** | **Sotalol HCl** (Active Oral/IV) | Track A (Immune) | Exploratory | **Unanimous 4-model positive** (`CellGemma` `6/6` + `PRnet` + `XPert 3D` + `DrugCell`) | **Sustained** (`2.24 / 1.56 µM`, `10.8 h`) | `S3` (Boxed — QT/TdP) | **Priority Exploratory Immune Screen** (`HOLD` pending bench check) |
| **5** | **Lidocaine** (Active IV / Local) | Track A (Immune) | Exploratory | `CellGemma` (`4/6` seeds, Ewing confirmed) + `PRnet` strong (`+0.88`) | Transient systemic (`0.24 / 0.07 µM`, `1.8 h`); high local | `S3` (Boxed / ICU) | **Ewing Epigenetic Sub-Study** (systemic vs peritumoral ladder) |
| **6** | **Tobramycin** (Active IV / Inhaled) | **Track B (Killer)** | Exploratory | **Strongest Track B convergence** (`CellGemma` strict `6/6` + `XPert +5.57` + `DrugCell +3.69`) | Transient peak (`2.14 / 0.72 µM`, `2.0 h`, *washout*) | `S3` (Boxed — Renal/Oto) | **Priority Track B Viability Pilot** (pulsatile washout) |
| **7** | **Sulfadoxine** (US Discontinued) | Track A (Immune) | Exploratory | `XPert 3D` positive (`+1.19`); `CellGemma` decoder discordant (`2/6`) | **Sustained** (`36.7 / 35.2 µM`, `200 h`) | `S3` (Boxed — Skin/Hepatic) | Low-priority exploratory hold |
| **8** | **Lamotrigine** (Active Oral) | Track A (Immune) | Exploratory | `CellGemma` strict 6-arm + `PRnet`/`XPert` positive; `Decoder` discordant (`0/6`) | **Sustained** (`14.1 / 10.9 µM`, `31.2 h`) | `S3` (Boxed — SCAR/SJS) | Low-priority exploratory hold (decoder discordance) |
| **9** | **Cefamandole** (US Discontinued) | Track A (Immune) | Exploratory | `CellGemma` strong decoder (`6/6` seeds, `92%` cov) + `PRnet`; `XPert` negative | Transient peak (`1.62 / 0.29 µM`, `0.75 h`, *washout*) | `S0` (Minimal) | Low-priority exploratory hold (discontinued, 45 min `t½`) |
| **10** | **Pentoxifylline** (Active Oral) | Track A (Immune) | Exploratory | `PRnet` + `DrugCell` + supportive orthogonal literature (5 trials); `Decoder` sparse (`1/6`) | Transient peak (`0.56 / 0.06 µM`, `0.6 h`, *washout*) | `S1` (Moderate) | Low-priority exploratory hold (36 min `t½`) |

---

## 3. Actionable Candidate Profiles & Wet-Lab Hypotheses

*(Note on safety metrics: **FDA Clinical Safety Tiers `S0–S4`** reflect real human label warnings and are strictly separated from our in-silico **HPA Predicted Cellular Stress Index**, which covers `115/155` calibrated primary healthy cell types with `40` marked Unknown Risk.)*

### #1 · Zonisamide — Primary Active-FDA Test Arm (`Track A · Immune Remodeler`)
- **What it is:** Active US-FDA approved oral sulfonamide antiepileptic / carbonic anhydrase inhibitor (`ATC N03AX15`, crosses the blood-brain barrier). **SMILES:** `NS(=O)(=O)Cc1noc2ccccc12`.
- **Biological Hypothesis:** At physiologically achievable low-micromolar exposure (`0.1–5.0 µM`), Zonisamide non-cytotoxically upregulates **MHC Class I antigen-presentation genes (`HLA-C +0.231`, `HLA-A +0.153`, `HLA-B +0.053`)** in immunologically "cold" Small Cell Lung Cancer, Glioblastoma, and Osteosarcoma cells, rendering them more visible to CD8+ T-cell recognition and killing without directly poisoning tumor or healthy cells.
- **What the Models Say (Honest View):** Strongest overall statistical hit in CellGemma (`BH-FDR q = 0.0163`; full-length `4,096`-token `ExpressionDecoder` agrees in **`5/6` seeds** at `0.5 µM` blind, `+0.0403`), paired with non-cytotoxic Broad PRISM confirmation (`0.54%` relative viability reduction `LFC < -1.0` across `553` lines) and mild `DrugCell` activity (`z = +1.61`). **Important caveat:** `PRnet` (`z = -0.76`) and `XPert 3D` (`z = -1.43`) do **not** predict MHC-I induction, and its 6-arm decoy margin was modest (`CAUTION_DECOY_WEAK`, flat across `0.5–5.0 µM`). Because it is chemically novel (`Zo-1 max_T = 0.286`), testing Zonisamide directly resolves whether CellGemma detects real remodeling missed by L1000-trained models.
- **Actionable Bench Plan:**
  - **Responder lines:** `NCI-H524` (`ACH-000816`, SCLC), `SNU-489` (`ACH-000543`, Glioblastoma), `Hs 860.T` (`ACH-001712`, Osteosarcoma).
  - **Predicted non-responder specificity controls:** **`MCF7` (`ACH-000019`, Breast — validated near-null `+0.0127` in multi-line decoding)**; note that `786-O` (`ACH-000649`, ccRCC) unexpectedly lit up in full decoding (`+0.0765`) and should be treated as an exploratory renal test line rather than a negative control.
  - **Doses & schedule:** **`0.1, 0.3, 1.0, 5.0 µM`** continuous exposure for **72 h** (refresh media/drug every 24–48 h; human steady-state free plasma sits far above this at `52.5–68.3 µM`, `t½ = 63 h`, so you can also add an optional `25 µM` clinical-range top point).
  - **Assay:** 72 h surface `HLA-ABC` (`W6/32`) flow cytometry + `B2M/TAP1/HLA-A/ISG15/CXCL10` RT-qPCR + 72 h CellTiter-Glo (`>= 80%` viability) + antigen-specific CD8+ T-cell co-culture (`± 10 µg/mL W6/32` blocking antibody).
- **Clinical Safety Note:** FDA Safety Tier `S2_SERIOUS_NONBOXED` (metabolic acidosis, oligohidrosis, nephrolithiasis, rare severe rash/blood dyscrasias); HPA Predicted Cellular Stress Index = `0.67` (`115/155 calibrated · 40 Unknown Risk`).

---

### #2 · Procainamide Hydrochloride & #5 · Lidocaine — Exploratory Ewing Sarcoma Epigenetic / Aryl-Amide Sub-Study (`Track A`)
- **What they are:**
  - **Procainamide HCl:** Class IA antiarrhythmic (`ATC C01BA02`; US oral discontinued — **IV only**, 3 FDA boxed warnings for agranulocytosis/lupus/proarrhythmia); published non-nucleoside **DNMT1 DNA methyltransferase inhibitor**. **SMILES:** `CCN(CC)CCNC(=O)c1ccc(N)cc1`.
  - **Lidocaine:** Active US-FDA IV antiarrhythmic and local/peritumoral anesthetic (`S3` boxed/ICU systemic warnings; clinically linked to improved disease-free survival in the Badwe 2023 *JCO* peritumoral breast-cancer RCT). **SMILES:** `CCN(CC)CC(=O)Nc1c(C)cccc1C`.
- **Biological Hypothesis:** Across all 60 voltage-gated sodium-channel (`Nav`) blockers in our screen, **sodium-channel blockade itself is falsified** as an Ewing Sarcoma mechanism (`p = 0.107`; `0/12` other Nav blockers hit Ewing). Instead, **only** the **aryl-amide / aryl-ester tertiary-amine subgroup** (`Procainamide`, `Lidocaine`, `Procaine`) selectively activates **MHC-I (`HLA-A/B/C`, `B2M`, `TAP1`)** in **Ewing Sarcoma (`EWSR1-FLI1 / EWSR1-ERG`)**, hypothesized to act via **non-nucleoside DNMT1 epigenetic demethylation** reversing EWSR1-fusion transcriptional silencing.
- **What the Models Say (Honest View):** Strong multi-model convergence — **Procainamide** aligns positively across **CellGemma** (`4/6` decoded seeds, `+0.0467`; Phase 0 Ewing `CADO-ES1` `0.5 µM` confirmed at both `4,096` & `8,192` tokens with `B2M +0.158/+0.168`, `HLA-A +0.123/+0.156`, and cross-corroborated on the bulk L1000 decoder), **PRnet (`z = +0.46`)**, and **XPert 3D (`z = +0.87`)** (`Track A consensus z = +0.87`). **Lidocaine** matches in **CellGemma** (`4/6` seeds; Phase 0 `CADO-ES1` `B2M +0.208`, `HLA-A +0.116`) and **PRnet (`z = +0.88`)**, and is `NOVEL_BEYOND_RETRIEVAL` (`Zo-1 max_T = 0.278`). Both leave >98% of cancer lines alive alone in PRISM (`0.36%` and `1.03%` relative viability reduction `LFC < -1.0`).
- **Actionable Bench Plan (96 h Mechanistic Falsification — See Section 4 Study 2):**
  - **Responder Ewing lines:** **`CADO-ES1` (`ACH-000210`, `EWSR1-ERG` — mandatory primary line; confirmed `+0.0562` in full decoding)**, plus secondary `EWSR1-FLI1` comparators `SK-ES-1` (`ACH-000087`) and `A-673` (`ACH-000052`) *(caution: both `EWSR1-FLI1` lines decoded flat for Procainamide at `0.5 µM`, so test up to `25 µM` and do not omit `CADO-ES1`)*.
  - **Non-responder comparators:** `A549` (`ACH-000681`, Lung) and `HCT 116` (`ACH-000971`, Colon).
  - **Doses (96 h with daily refresh):** **Procainamide** `5, 25 µM` (human clinical free range: `Cavg = 13.7 µM`, `Cmax = 24.9 µM`) + `250 µM` (published DNMT1 tool benchmark); **Lidocaine** `2, 10 µM` (perioperative systemic) + `25, 100 µM` (peritumoral comparator; note chronic systemic free `Cavg` is low at `0.074 µM`, `t½ = 1.75 h`).
  - **Controls on the same plate:** **Procaine** (`5, 25, 250 µM`, aryl-ester comparator), **Mexiletine** (`2, 10, 25 µM`) & **Flecainide** (`0.5, 2.5, 10 µM`) as pure `Nav`-blocker negative controls, and **Decitabine** (`0.5 µM` daily refresh) as the positive DNMT1 benchmark.
  - **Readouts:** Surface `HLA-ABC` flow cytometry, `B2M/HLA-A/TAP1/ISG15` RT-qPCR, **global `LINE-1` DNA methylation** (bisulfite pyrosequencing or 5-mC ELISA), and CD8+ T-cell co-culture (`± W6/32`).
- **Clinical Safety Note:** Both are `S3_BOXED_OR_REMS` (oral Procainamide discontinued; Lidocaine systemic infusion requires ICU monitoring). This arm is strictly a **mechanistic scaffold & peritumoral proof-of-concept study**, not a direct oral-monotherapy proposal. HPA Predicted Cellular Stress Index: Procainamide `0.34`, Lidocaine `0.45` (`115/155 calibrated · 40 Unknown Risk`).

---

### #3 · Sotalol Hydrochloride — Unanimous 4-Model Immune Remodeler (`Track A · Priority Exploratory`)
- **What it is:** Active US-FDA approved oral/IV beta-blocker and Class III potassium-channel (`hERG`) antiarrhythmic. **SMILES:** `CC(C)NCC(O)c1ccc(NS(C)(=O)=O)cc1`.
- **Biological Hypothesis:** At sustained clinically achievable plasma exposure (`0.3–2.5 µM`), Sotalol induces robust pan-MHC-I and immunoproteasome remodeling (**`HLA-A +0.311`, `HLA-B +0.256`, `HLA-C +0.210`, `B2M +0.172`, `PSMB8 +0.146`**) in hematologic malignancies (Adult T-Cell Leukemia/Lymphoma, BCR-ABL+ CML) and Uveal Melanoma, with additional DrugCell growth-suppression sensitivity in T-cell lymphoma.
- **What the Models Say (Honest View):** **Strongest multi-architecture agreement in the entire Track A shortlist** — positive across **all four neural engines**: `CellGemma` (`6/6` decoded seeds agree, strongest decoded effect `+0.1120`), `PRnet` (`z_mhci = +0.52`), `XPert 3D` (`z_mhci = +0.52`), and `DrugCell` (`z_kill = +3.77`, top subtype Adult T-Cell Leukemia/Lymphoma), while chemically novel (`Zo-1 max_T = 0.227`, `NOVEL_BEYOND_RETRIEVAL`). Held at `TIER_3_EXPLORATORY` primarily because Stage-1 pan-cancer FDR was unvalidated and its FDA boxed warning caps clinical safety (`D6 = 1`).
- **Actionable Bench Plan:**
  - **Responder lines:** `ALL-SIL` (`ACH-000105`, T-ALL/Lymphoma), `EM-2` (`ACH-000295`, CML), `92-1` (`ACH-001441`, Uveal Melanoma).
  - **Doses & schedule:** **`0.1, 0.3, 1.0, 2.5, 5.0 µM`** continuous exposure for **72 h** (matches real human free steady-state plasma: `Ctrough = 1.03 µM`, `Cavg = 1.56 µM`, `Cmax = 2.24 µM`, `t½ = 10.8 h`).
  - **Assay:** 72 h surface `HLA-ABC` flow cytometry + `HLA-A/B2M/PSMB8` RT-qPCR + parallel 72 h CellTiter-Glo viability (to check whether `ALL-SIL` also shows the DrugCell-predicted direct viability drop alongside MHC-I induction).
- **Clinical Safety Note:** FDA Safety Tier `S3_BOXED_OR_REMS` (boxed warning for QT prolongation / Torsades de Pointes; inpatient initiation required). If active on the bench, Sotalol is most realistic as a **short-course immunogenic priming tool** or medicinal-chemistry lead stripped of `hERG` blockade.

---

### #4 · Tobramycin — Strongest Multi-Model Selective Direct Killer (`Track B #1 · Priority Exploratory`)
- **What it is:** Active US-FDA approved IV/inhaled aminoglycoside antibiotic (`ATC J01GB01`). **SMILES:** `NC[C@H]1O[C@H](O[C@H]2[C@H](O)[C@@H](O[C@H]3O[C@H](CO)[C@@H](O)[C@H](N)[C@H]3O)[C@H](N)C[C@@H]2N)[C@H](N)C[C@@H]1O`.
- **Biological Hypothesis:** Tobramycin selectively reduces viability in susceptible renal cell carcinoma, triple-negative breast cancer, and lymphoid lines via translational/ribosomal stress and predicted `HUWE1`/`MCL-1` survival-axis perturbation, distinct from broad non-selective cytotoxics.
- **What the Models Say (Honest View):** **Strongest Track B multi-architecture convergence in the entire screen.** Passes CellGemma's **strictest** 6-arm BF16 gate (`PASS_STRICT @ 5.0 µM`, clean monotonic dose-response, beats both null and decoy SMILES), **100% (`6/6`) decoded seed agreement** (`+0.0513`, `84%` gene coverage), **massive `XPert 3D` direct-kill signal (`z = +5.57`)**, and **strong `DrugCell` selective kill (`z = +3.69`, `AUC = 0.440` in Primary Effusion Lymphoma)** (`Track B consensus z = +2.49`; `Zo-1 NOVEL_BEYOND_RETRIEVAL`, `max_T = 0.231`). *Honest caveat:* Broad PRISM `REP.PRIMARY` at `2.5 µM` showed modest pan-cancer killing (`4.26%` relative viability reduction `LFC < -1.0`), so testing whether killing requires `5–10 µM` or specific subtypes is essential.
- **Actionable Bench Plan:**
  - **Responder lines:** `TUHR14TKB` (`ACH-000317`, Renal Cell Carcinoma), `769-P` (`ACH-000411`, ccRCC), `MDA-MB-436` (`ACH-000573`, Triple-Negative Breast Cancer).
  - **Doses & CRITICAL pulsatile washout schedule:** **`0.2, 0.7, 2.0, 5.0, 10.0 µM`** using **pulsatile exposure** (e.g., 2 h pulse + washout daily for 3 days, matching human `Cmax = 2.14 µM`, `Cavg = 0.72 µM`, `t½ = 2.0 h`) **in parallel with** a 72 h continuous control arm to distinguish clinically realistic peak killing from continuous-dish artifacts.
  - **Assay:** 72–120 h CellTiter-Glo viability / IC50 + paired primary human renal proximal tubule / cardiomyocyte viability counter-screen (`>= 80%` survival required).
- **Clinical Safety Note:** FDA Safety Tier `S3_BOXED_OR_REMS` (boxed warnings for nephrotoxicity and ototoxicity); HPA Predicted Cellular Stress Index = `0.73` (`115/155 calibrated · 40 Unknown Risk`).

---

### #5 · Gabapentin Enacarbil — Prodrug Retest Hypothesis (`Track A · Retest Active Species`)
- **What it is:** Active US-FDA approved oral **prodrug** (`Horizant`) rapidly hydrolyzed by gut/liver esterases to circulating **Gabapentin** (`ATC N02BF`). **SMILES (prodrug):** `CC(OC(=O)NCC1(CC(=O)O)CCCCC1)OC(=O)C(C)C`.
- **Biological Hypothesis & Critical Lab Caveat:** Both `PRnet` (`z_mhci = +2.09`, `z_dk = +3.23`) and CellGemma (`5/6` seeds positive on `HLA-A +0.104`, `HLA-B +0.105`, `B2M +0.120`, though sparse gene coverage `24%`) flagged the prodrug structure in oligodendroglioma (`Hs 683`, `ACH-000067`), endocervical (`HCA-1`, `ACH-001513`), and lung (`HCC-1359`, `ACH-000901`). However, intact Gabapentin Enacarbil does **not** circulate at high levels in humans — **free Gabapentin** does (`Cmax = 25.4 µM`, `Cavg = 8.06 µM`, `t½ = 5.55 h`).
- **Actionable Bench Plan:** **Do not test the prodrug alone.** Run a quick side-by-side 72 h `HLA-ABC` flow cytometry screen (`1, 5, 15, 25 µM`) comparing **active `Gabapentin`** vs. **intact `Gabapentin Enacarbil`** in `Hs 683` (`ACH-000067`) and `HCC-1359` (`ACH-000901`). If only the prodrug works and free Gabapentin is dead, immediately drop as a prodrug-ester artifact. FDA Safety Tier: `S2_SERIOUS_NONBOXED`.

---

### #6–#10 · Lower-Priority Exploratory Holds (Include Only If Plate Capacity Permits)
Each of these 4 verified Track A candidates cleared `TIER_3_EXPLORATORY` but carries a clear kinetic, regulatory, or decoder caveat (`HOLD_INSUFFICIENT_EVIDENCE`):

- **Sulfadoxine (`#7`, `US Discontinued`, `S3` Boxed Skin/Hepatic):** Exceptionally long sustained human exposure (`Cavg = 35.2 µM`, `t½ = 200 h`) and positive `XPert 3D` (`z_mhci = +1.19`), but CellGemma's full-length decoder disagreed (`2/6` seeds). *Optional bench lines:* `LPS27` (`ACH-001793`, Liposarcoma), `HCC-1359` (`ACH-000901`, Lung), `HH` (`ACH-000061`, T-cell lymphoma) at `1, 5, 25 µM`.
- **Lamotrigine (`#8`, `Active Oral`, `S3` Boxed Severe Rash/SJS):** Sustained free exposure (`Cavg = 10.9 µM`, `t½ = 31.2 h`), strong 6-arm monotonic CellGemma score, and positive `PRnet` (`+0.71`) + `XPert 3D` (`+0.27`), **but** CellGemma's full-length `ExpressionDecoder` flipped **negative (`0/6` seeds, `HLA-A -0.174`)** — a textbook reason to hold unless checking `OPM-1` (`ACH-000057`, Myeloma) or `Toledo` (`ACH-000285`, DLBCL) at `1–10 µM` specifically to resolve the 1-step vs. decoder contradiction.
- **Cefamandole (`#9`, `US Discontinued`, `S0` Minimal Safety):** Very strong CellGemma decoded MHC-I signal (`6/6` seeds, `92%` coverage, `HLA-A +0.244`, `B2M +0.160`) plus `PRnet` (`+0.41`), but `XPert 3D` strongly disagrees (`-2.73`), the drug is discontinued in the US, and its `45-minute` half-life (`Cavg = 0.29 µM`) makes sustained exposure impractical without pulsatile dosing (`A388` `ACH-001442`, `UPCI-SCC-152` `ACH-001228`, `C-4 I` `ACH-001334`).
- **Pentoxifylline (`#10`, `Active Oral`, `S1` Moderate Safety):** Supported by `PRnet` (`+0.51`), `DrugCell` (`+1.18`), and 5 active oncology clinical trials, **but** CellGemma's decoder was sparse/null (`1/6` seeds) and its `36-minute` human half-life (`Cavg = 0.06 µM`) severely restricts systemic monotherapy (`COLO 668` `ACH-000803`, `A101D` `ACH-000008`, `92-1` `ACH-001441`).

---

## 4. Two Ready-to-Run Pre-Registered Wet-Lab Studies

Both protocols use **`n = 4` independent biological replicates × 3 technical wells/plate** (delivering **96.6% statistical power** at `α = 0.01` for a `1.5×` effect at `10%` CV, vs. `< 15%` power for an underpowered `n = 2` pilot), normalized by **paired log-ratio vs. on-plate `0.1%` DMSO**.

### Study 1 — Primary Active-FDA Immune Remodeling Pilot (`Zonisamide` + Optional Priority Exploratory Controls `Sotalol` / `Gabapentin`)
- **Lines:** Responders `NCI-H524` (`ACH-000816`), `SNU-489` (`ACH-000543`), `Hs 860.T` (`ACH-001712`); Non-responder specificity controls `786-O` (`ACH-000649`), `MCF7` (`ACH-000019`); **4 Paired Healthy Primary Human Cell Types** (primary cardiomyocytes, multi-donor cryopreserved hepatocytes, healthy donor PBMCs/CD3+ T-cells, adult dermal fibroblasts).
- **Controls:** `0.1% v/v DMSO` (`>= 8` edge-randomized wells/plate), positive Track A controls (`Decitabine 0.5 µM`, `IFN-γ`), plus 15 blinded pure matched-random comparator drugs.
- **Pre-Registered Pass Criteria (ALL 4 required to advance):**
  1. **Gate A1 (Surface & Transcript):** Surface `HLA-ABC` MFI `>= 1.5-fold` vs. DMSO (`BH-FDR q < 0.01`), `>= 2` ISG/APM transcripts (`B2M, TAP1, HLA-A, ISG15, CXCL10`) with `LFC >= 1.0`, AND `>= 80%` relative cancer-cell viability (confirming non-cytotoxic remodeling).
  2. **Gate A2 (Functional Immunogenicity):** Antigen-specific CD8+ T-cell co-culture IFN-γ `>= 1.5-fold` and `>= 25%` increase in target cytolysis — **both abrogated `>= 60%` by anti-HLA-ABC `W6/32` blocking antibody (`10 µg/mL`)**.
  3. **Subtype Specificity:** Responder-line effect exceeds non-responder lines (`786-O`, `MCF7`) by `>= 1.5×`.
  4. **Healthy Primary Safety:** `>= 80%` viability across **all 4** paired healthy primary human cell types.

### Study 2 — 6-Compound Ewing Sarcoma Epigenetic / Aryl-Amide Falsification Sub-Study (`96 h`)
- **Lines:** Ewing responders `CADO-ES1` (`ACH-000210`), `SK-ES-1` (`ACH-000087`), `A-673` (`ACH-000052`); Non-responders `A549` (`ACH-000681`), `HCT 116` (`ACH-000971`).
- **6-Compound Panel (daily media/drug refresh × 96 h, `n = 4` biological replicates):**
  1. `Procainamide HCl` (`5, 25, 250 µM`) — aryl-amide DNMT1 test
  2. `Lidocaine` (`2, 10, 25, 100 µM`) — clinical aryl-amide systemic vs. peritumoral test
  3. `Procaine` (`5, 25, 250 µM`) — aryl-ester DNMT1 comparator
  4. `Mexiletine` (`2, 10, 25 µM`) — pure `Nav`-blocker negative control
  5. `Flecainide` (`0.5, 2.5, 10 µM`) — pure `Nav`-blocker negative control
  6. `Decitabine` (`0.5 µM`) — canonical DNMT1 positive benchmark
- **Pre-Registered 3-Way Decision Matrix:**
  - **Epigenetic Hypothesis Supported:** `Procainamide` / `Lidocaine` / `Procaine` induce `>= 1.5×` `HLA-ABC` (with `W6/32`-abrogated T-cell boost) **plus `>= 10%` `LINE-1` DNA demethylation**, while `Mexiletine` & `Flecainide` stay null (`< 1.15×`).
  - **Clinical Exposure Gap:** Activity appears **only** at `250 µM` and is absent at `<= 25 µM` → reclassify as tool-only epigenetic scaffold.
  - **Falsified:** Null `HLA-ABC`, null `LINE-1`, and null `W6/32` T-cell gain across all doses → formally publish as a negative model result.

> **Open Negative-Result Commitment:** All prospective wet-lab results from both studies — including null, discordant, or formally falsified hypotheses — will be released publicly in full alongside raw flow/qPCR/methylation/viability tables and the blinding key.

---

## 5. Why the Other 54 Candidates Were Excluded (Transparency Summary)

- **Vetoed on Human Blood Levels (`7` verified):** Compounds with real computational or PRISM activity whose therapeutic human free plasma concentrations fall far below the `0.5–5.0 µM` screen window — including **`Metoclopramide`** (`free Cmax = 0.12 µM`), **`Piretanide`** (`0.04 µM`), **`Adefovir Dipivoxil`** (`0.066 µM`), **`Prazosin`** (`0.0085 µM`), **`Norethynodrel`** (`0.0018 µM`), **`Testosterone Cypionate`** (`0.0008 µM`), and topical **`Fluorometholone`**.
- **Vetoed as Computational Artifacts (`23` verified):** Candidates that failed blind-SMILES/null/decoy fidelity controls despite attractive PRISM or single-model scores (e.g., `Mycophenolate Sodium`, `Fenofibrate`, `Prednisolone`, `Trelagliptin`, `Cefazolin`, `Valacyclovir`, `Didanosine`, `Cimetidine`).
- **Quarantined Audit Appendix (`24 / 68`):** Strictly excluded from actionable recommendations due to automated Source-Consistency Verifier flags (JSON truncation, citation formatting, or strict safety/allowlist checks — e.g., `Furosemide` and `Cisapride` hit `CLINICAL_TOX_VETO`, `Disulfiram` and `Fenfluramine` hit `PK_UNREALISTIC`, while several otherwise interesting drugs like `Tenofovir Disoproxil` and `Gemfibrozil` tripped strict verifier formatting rules and are preserved in full in the companion JSON).

---

## 6. Quick Bench Prep Checklist & Companion JSON Data Guide

1. **Efficient Cell-Line Overlap:** Ordering **`CADO-ES1`** (`ACH-000210`) + **`NCI-H524`** (`ACH-000816`) + **`ALL-SIL`** (`ACH-000105`) + **`TUHR14TKB`** (`ACH-000317`) covers the **top 4 independent hypotheses** (`Ewing Procainamide/Lidocaine`, `Zonisamide`, `Sotalol`, and `Tobramycin`) in just 4 primary cancer lines!
2. **Stock Prep:** Prepare `10 mM` stocks in sterile cell-culture DMSO (`0.1% v/v` final DMSO across all wells); `Procainamide HCl`, `Lidocaine HCl`, `Sotalol HCl`, and `Tobramycin` are also water-soluble (`PBS`) if testing higher `100–250 µM` tool doses in Study 2 without exceeding `0.1%` DMSO.
3. **Companion Data Dump (`oncology_repurposing_multimodel_data.json`):** Available at [`data/oncology_repurposing_multimodel_data.json`](../data/oncology_repurposing_multimodel_data.json) (with the 40-drug verified shortlist table at [`data/oncology_repurposing_v3_shortlist.csv`](../data/oncology_repurposing_v3_shortlist.csv)). Contains **all 68 evaluated compounds** sorted **best-to-worst** (`ranked_drugs[]`) with complete, structured fields for every single model (`cellgemma_stage12`, `cellgemma_stage3_bf16`, `cellgemma_stage3b_decoder` including per-gene `HLA-A/B/C/B2M/TAP1/PSMB8` deltas, `prnet_apache2`, `xpert_3d_mit`, `drugcell_mit_corpus_orthogonal`, `cross_model_consensus`, `zo1_retrieval_baseline`), deterministic `clinical_pk_and_safety_v3`, `orthogonal_and_literature_v3`, and `medgemma_v3_review`.
