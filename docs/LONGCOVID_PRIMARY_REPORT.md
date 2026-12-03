# Non-Cancerous Primary Human Long-COVID (PASC) — 9-Endotype × 27-Primary-Cell Repurposing & Molecular Evolution Report

> **License: [CC BY 4.0](../LICENSE) — Free for any use with attribution.**
> **Preclinical *In Silico* Research Hypothesis Only — Not Medical Advice.**
> All results below are computational predictions generated with Google DeepMind's open-weights virtual cell model ([`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b), Apache 2.0) on **27 authentic, non-cancerous primary human single-cell baselines** from the Human Protein Atlas (`rna_single_cell_type.tsv`), perturbed into active Long-COVID transcriptional states (`100%` of pathogenic endotype genes live in `Source:`).
> Every reported generic, clinical-trial benchmark, and evolved blueprint in this report was evaluated in unmodified BF16 precision under official **Canonical Drug-First** prompt formatting (`[Drug | Source | Mean]`), with strictly anonymized (`Compound_X`) evaluation for all evolved designs and their paired generic seeds.
> **List 1 (Existing Off-Patent Generics)** and **List 2 (SEPARATE: Theoretical Evolved Blueprints)** are strictly separated throughout this report and across all data files.

---

## 1. Executive Summary & Upgrade Over Cancer-Line Proxies

To eliminate immortalized cancer-cell artifacts, we replaced cancer-line proxies with **27 authentic, non-cancerous primary human cell types** (3 tissue-matched primary human cell types per each of the 9 Long-COVID endotypes — including real human **microglia, astrocytes, brain excitatory neurons, vascular endothelial cells, pericytes, skeletal myonuclei, cardiomyocytes, enteroendocrine cells, mast cells, basophils, plasma cells, and alveolar type 2 cells**), perturbed into an active Long-COVID disease state.

| Metric | Prior Cancer-Line LC Screen | **Non-Cancer Primary Human LC Test** |
| :--- | :---: | :---: |
| **Cell Baselines** | 21 DepMap cancer cell lines (resting) | **27 HPA Primary Human Tissues (Active LC-State, 0 cancer lines)** |
| **Clinical Library Screened** | `12,136` clinical small molecules × 21 lines | **`12,136` clinical small molecules × 27 primary human cell types** |
| **Clean Evolved Analogs Evaluated** | 27 pairs (cancer-line proxies) | **`92,867` PAINS/SMARTS-clean analogs across 27 primary human cell types** |
| **Verified Target-Cell Wins (`Compound_X`)** | `20 / 27` (`74.1%`) | **`22 / 27` (`81.5%`)** *(existing off-patent generic held `#1` on `5/27`)* |
| **Verified Wins on BOTH Target & 3-Primary-Cell Mean** | `16 / 27` (`59.3%`) | **`18 / 27` (`66.7%`)** *(all `5/5` top finalists beat seed on `20/22` winning pairs)* |
| **Strict Off-Patent IP Audit (`270` seeds + `27` winners)** | — | **`0` patented/≥2012 seeds · `0` clinical-library collisions (100% IP-clean)** |

![Non-Cancer Primary Human 27-Cell Molecular Evolution Gains](../figures/longcovid_primary_27cell_gains.png)

### Active Long-COVID Primary Human Baseline Construction
For full independent reproducibility using stock Hugging Face [`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b) (supported directly by [`scripts/verify_single_drug.py`](../scripts/verify_single_drug.py)):
- Healthy primary human expression profiles are loaded from the Human Protein Atlas single-cell dataset (`rna_single_cell_type.tsv`) and transformed as `log2(1 + nCPM)` across the 19,720 CellGemma genes.
- To establish an active Long-COVID transcriptional state in each tissue-matched cell type, pathogenic `dn_genes` for the target endotype are elevated into the cell's active top-expressed range (`max(v + 3.5, p95 + 1.5 + (p99 - p95) * (1 - rank / N))`), while depleted protective `up_genes` are attenuated (`0.15 × v`), ensuring `100%` of pathogenic endotype genes are live inside the top-1,000 `Source:` context.
- Every score uses the chronic-safe, non-cytotoxic objective (`Target Effect - 0.45 × max(0, UPR Stress) - 0.25 × max(0, Pro-Apoptotic Death)`), excluding WHO ATC `L01` antineoplastic drugs and enforcing Blood–Brain Barrier (`BBB`) permeability criteria (`MW ≤ 450 Da`, `TPSA ≤ 90 Å²`, `HBD ≤ 3`) for Neuroinflammation / Brain Fog (`LC_NEURO_BRAINFOG`).

---

## 2. List 1 — Existing Off-Patent Generics vs. 20 Clinical-Trial Benchmarks (Non-Cancer Primary Human Cells)

> [!NOTE]
> **Relative Baseline Calibration & Chronic-Safety Curation:** Because primary human cells sit `1.5–4.4` raw points below immortalized cancer lines, every table and data file reports **both** the raw canonical 3-primary-cell mean AND **`+Mid` elevation above the endotype's median off-patent baseline** (per-cell baselines recorded in [`data/primary_cells_longcovid_27_reference.csv`](../data/primary_cells_longcovid_27_reference.csv)). Non-oral, oncology TKI, diagnostic, or withdrawn hits (`Clobetasol Propionate` topical steroid, `Sunitinib` TKI, `Cerivastatin` withdrawn) are explicitly flagged in the machine-readable CSV/JSON and excluded from systemic oral shortlists.

| # | Long-COVID Endotype | 3 Real Non-Cancer Primary Human Cell Types | Top Zero-Shot Clinical-Trial Anchors (`Raw` / `+Mid`, Cells > Mid) | Top Vetted Systemic Oral Off-Patent Generics (`Raw` / `+Mid`, `Death`) | Biological Highlight |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **IFN / Myeloid** (`LC_IFN_MYELOID`) | `monocytes`, `macrophages`, `cdcs` | **Fluvoxamine (`+3.34` / `+7.78`, 3/3)**, **Aspirin (`-0.07` / `+4.37`, 3/3)**, **Pioglitazone (`-1.30` / `+3.14`, 3/3)** | **Fluvoxamine (`+3.34`, `dth -0.2`)**, **Nomegestrol (`+2.04` / `+6.48`, `dth -2.1`)**, **Doxylamine (`+1.72` / `+6.16`)**, **Phenylephrine (`+1.04` / `+5.48`)** | **Fluvoxamine** ranks `#1` overall; **Maraviroc** (CCR5 Long-COVID trial) validates `3/3` above median (`+1.16` raw / `+4.13` above median in primary `cdcs`). |
| **2** | **Mito / OXPHOS** (`LC_MITO_OXPHOS`) | `myonuclei`, `cardiomyocytes`, `myosatellite cells` | **Celecoxib (`+1.72` / `+3.59`, 3/3)**, **Doxycycline (`+0.80` / `+2.66`, 3/3)**, **Fluvoxamine (`+0.70` / `+2.56`, 3/3)** | **Carbamazepine (`+7.15` / `+9.02`, `dth -0.7`)**, **Phenylephrine (`+6.75` / `+8.62`, `dth -0.4`)**, **Loperamide (`+4.83`, `dth -1.1`)**, **Medrogestone (`+4.06`, `dth -2.3`)** *(Clobetasol topical excluded)* | **Carbamazepine** leads systemic oral generics across `3/3` muscle/heart lineages (`myonuclei +7.96`, `cardiomyocytes +6.77`, `myosatellite +6.74`). |
| **3** | **Vascular / Microclot** (`LC_COMPLEMENT_THROMBO`) | `vascular endothelial cells`, `pericytes`, `lymphatic endothelial cells` | **Metformin (`+2.53` / `+3.96`, 3/3 — #1)**, **Pentoxifylline (`+2.25` / `+3.68`, 3/3)**, **Maraviroc (`+1.68` / `+3.11`, 3/3)**, **Colchicine (`+1.10`, 3/3)** | **Verapamil (`+2.03` / `+3.47`, 3/3, `dth -1.6`)**, **Ornidazole (`+1.35`, 2/3)**, **Procainamide (`+0.92`, 3/3)** *(Sunitinib TKI excluded)* | **Metformin** (COVID-OUT trial), **Pentoxifylline**, **Maraviroc**, & **Colchicine** all validate `3/3` directly on primary human vascular endothelium and pericytes. |
| **4** | **Brain Fog [BBB ✓]** (`LC_NEURO_BRAINFOG`) | `microglia`, `astrocytes`, `brain excitatory neurons` | **Fluvoxamine (`+4.45` / `+6.48`, 3/3 — #1)**, **Doxycycline (`+0.31` / `+2.34`, 3/3)** | **Medrogestone (`+5.20` / `+7.22`, `dth -3.0`)**, **Fluvoxamine (`+4.45`, `dth -0.4`)**, **Phenylephrine (`+2.96`, `dth -0.9`)**, **Ciclopirox (`+2.83`)**, **Carbamazepine (`+2.19`, `dth -0.5`)** | Major upgrade over cancer-line proxies (where all benchmarks were `≤ -0.03`): **Fluvoxamine** jumps to `+4.45` (`3/3` positive) across real human brain cells. |
| **5** | **T-Cell Exhaustion** (`LC_TCELL_EXHAUST`) | `t-cells`, `nk-cells`, `innate lymphoid cells` | **Fluvoxamine (`+4.29` / `+5.79`, 3/3)**, **Pioglitazone (`+1.28` / `+2.78`, 3/3)**, **Metformin (`-0.07` / `+1.42`, 3/3)** | **Medrogestone (`+6.68` / `+8.17`, `dth -1.4`)**, **Fluvoxamine (`+4.29`)**, **Cefmenoxime (`+3.60`, parenteral)**, **Tolmetin (`+1.13`)** | **Medrogestone** and **Fluvoxamine** lead primary T-cells, NK-cells, and innate lymphoid cells cleanly (`3/3`). |
| **6** | **GI / Serotonin** (`LC_GI_SEROTONIN`) | `enterocytes`, `colonocytes`, `enteroendocrine cells` | **Fluvoxamine (`+3.17` / `+6.41`, 3/3 — #1)**, **Pentoxifylline (`+1.18` / `+4.41`, 3/3)**, **Pioglitazone (`+0.35`, 3/3)** | **Abiraterone Acetate (`+4.78` / `+8.01`, `dth -1.3`)**, **Mifepristone (`+3.43`)**, **Fluvoxamine (`+3.17`, `dth -0.1`)**, **Adenosine (`+3.05`, `dth -2.2`, IV)** *(Clobetasol & Sunitinib excluded)* | **Fluvoxamine** validates as the `#1` benchmark directly in primary human enterocytes, colonocytes, and serotonin-producing enteroendocrine cells. |
| **7** | **Mast Cell / MCAS** (`LC_MAST_MCAS`) | `mast cells`, `basophils`, `neutrophils` | **Fluvoxamine (`+4.77` / `+4.45`, 3/3)**, **Maraviroc (`+2.17` / `+1.85`, 3/3)**, **Metformin (`+1.38`)**, **Pioglitazone (`+1.24`)** | **Fluvoxamine (`+4.77`)**, **Phenylephrine (`+4.13`, `dth -0.3`)**, **Clopidogrel (`+3.58`, `dth -0.2`)**, **Mozavaptan (`+2.54`)** *(Cerivastatin withdrawn excluded)* | Real primary human mast cells, basophils, and neutrophils validate Fluvoxamine, Maraviroc, Phenylephrine, and Clopidogrel. |
| **8** | **B-Cell / AutoAb** (`LC_BCELL_AUTOAB`) | `b-cells`, `plasma cells`, `pdcs` | **Doxycycline (`-0.21` / `+4.27`, 3/3)**, **Montelukast (`-0.52` / `+3.97`, 3/3)**, **Metformin (`-1.37` / `+3.11`)** | **Quinine Sulfate (`+2.28` / `+6.76`, `dth -0.3`)**, **Medrogestone (`+1.82` / `+6.30`, `dth -2.0`)**, **Pyridoxine / Vit B6 (`+1.13` / `+5.61`)**, **Fluconazole (`+0.56`)** *(Clobetasol topical excluded)* | **Quinine**, **Medrogestone**, & **Vitamin B6 (`Pyridoxine`)** beat all 20 benchmarks cleanly across `3/3` primary B-cell, plasma-cell, and pDC lineages. |
| **9** | **Pulmonary Fibrosis** (`LC_PULM_FIBROSIS`) | `alveolar cells type 2`, `fibroblasts`, `respiratory ciliated cells` | **Pioglitazone (`+1.90` / `+3.69`, 3/3 — #1)**, **Fluvoxamine (`+1.39` / `+3.18`, 3/3)**, **Metformin (`+1.20`)**, **Doxycycline (`+1.13`, 3/3)** | **Mozavaptan (`+2.18` / `+3.97`, `dth -0.5`)**, **Vernakalant (`+1.87`, IV)**, **Quinine Sulfate (`+1.68`)**, **Sorbitol (`+1.42`)**, **Ketotifen (`+1.28`)** | All 4 major antifibrotic/anti-inflammatory clinical-trial anchors validate `> +1.1` raw on primary human alveolar, fibroblast, and ciliated lung cells. |

Full machine-readable tables covering all **108 evaluated off-patent generics** (`12` per endotype with route/safety curation) and all **180 zero-shot clinical-trial benchmark evaluations** (`20` trial drugs × `9` endotypes) are included in [`data/generics_longcovid_primary_9endotypes.csv`](../data/generics_longcovid_primary_9endotypes.csv) and [`data/benchmarks_longcovid_primary_clinical_trials.csv`](../data/benchmarks_longcovid_primary_clinical_trials.csv).

---

## 3. List 2 — SEPARATE: Theoretical Off-Patent-Seeded Evolved Blueprints

> [!WARNING]
> **Theoretical *In Silico* Blueprints Only (Not Approved Drugs, Not Synthesized).**
> Every molecule below was evolved exclusively from **100% IP-clean off-patent generic seed pools (`0/270` patented/≥2012 seeds; `0/27` clinical-library collisions)** across `92,867` PAINS/Brenk/reactive-SMARTS-clean analogs and verified **strictly blind (`Compound_X`, drug name hidden)** under official Canonical Drug-First evaluation across all 3 primary human cell types of each endotype.
> On **`22 / 27` (`81.5%`)** primary human cell types, an evolved blueprint outperformed the best existing off-patent generic (`18 / 27` = `66.7%` won on BOTH the target cell and the 3-primary-cell endotype mean). On the remaining **`5 / 27` (`18.5%`)** pairs (`myosatellite cells`, `microglia`, `astrocytes`, `innate lymphoid cells`, and `enterocytes`), the existing off-patent generic (**Medrogestone** in 4 pairs; **Diphenhydramine** in 1 pair) held `#1` and is not superseded in List 2.

![Top 6 Non-Cancer Primary Human Evolved Blueprints](../figures/longcovid_primary_top6_before_after.png)

### Top 6 Cleanest Cross-Tissue Primary Human Evolved Champions (`Top5 = 5/5` Beat Best Generic Seed)

| Endotype · Target Primary Human Cell | Off-Patent Pool Parent → Evolved Blueprint | Target (`Seed → Evo`, Δ) | 3-Primary-Cell Mean (`Δ3c`) | Safety (`Stress / Death`) | MedChem (`QED / SA / TPSA`) | Canonical SMILES |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **IFN Myeloid** · `macrophages` | **Ketamine** *(best seed Nomegestrol)* → **Methylpyridine-Benzyl Cyclohexylamine** | `-0.48 → +6.75` (**`+7.23`**) | **`+4.54`** (`3/3` · **`+2.26`**, > Fluvoxamine `+3.34`) | **`-0.14`** / `+0.67` | **`0.906` / `2.51`** / `24.9 Å²` | `CNC1(c2ccccc2Cc2cccc(C)n2)CCCCC1` |
| **Pulm Fibrosis** · `fibroblasts` | **Valdecoxib** → **Fluoro-Pyridine Valdecoxib Analog** | `+5.89 → +8.37` (**`+2.48`**) | **`+4.38`** (`3/3` · **`+1.89`**, **`2.3×` Pioglitazone**) | `+2.13` / **`-0.51`** | `0.697` / **`2.83`** / `125.1 Å²` | `Cc1onc(-c2cc(F)ccc2CN)c1-c1ccc(S(=O)(=O)CN)cn1` |
| **GI / Serotonin** · `colonocytes` | **Tolmetin** *(best seed Bupivacaine)* → **Pyridine-Pyrrole Tolmetin Analog** | `+2.90 → +4.94` (**`+2.04`**) | **`+1.63`** (**`+1.67`**) | **`-0.97`** / `+0.15` | **`0.909` / `2.62`** / `55.1 Å²` | `Cc1ccc(CCc2cc(C)c(CC(=O)O)n2C)cn1` |
| **Vascular / Clot** · `vascular endothelial cells` | **Diamthazole** *(best seed Fenofibrate)* → **Dicyano-Carbamate Benzothiazole** | `+4.74 → +6.23` (**`+1.49`**) | **`+4.96`** (`3/3` · **`+2.05`**, **`2.0×` Metformin**) | `+1.57` / **`-2.29`** *(cytoprotective)* | `0.634` / `3.41` / `105.3 Å²` | `CCN(CCNC(=O)OC)C(C)(C)C(C#N)(C#N)Cc1ccc2nc(N(C)C)sc2c1` |
| **Mast / MCAS** · `basophils` | **Imiquimod** → **Amino-Hydroxy Imidazoquinolinol** | `+9.14 → +11.39` (**`+2.25`**) | **`+6.05`** (`3/3` · **`+0.73`**, > Fluvoxamine `+4.77`) | `+0.94` / `+1.19` | `0.670` / `3.53` / `97.2 Å²` | `CC(CO)C(N)Cn1cnc2c(O)nc3ccccc3c21` |
| **Brain Fog [BBB ✓]** · `brain excitatory neurons` | **Phenylephrine** → **Chloro-Fluoroethyl Phenylephrine** | `+1.41 → +2.23` (**`+0.82`**) | **`+2.37`** (`3/3` · **`+0.82`**, `microglia +4.33`) | `+1.36` / **`-0.25`** | **`0.814`** / `3.09` / **`32.3 Å²`** | `CNC[C@H](O)c1cccc(Cl)c1CCF` |

*(Additional high-QED primary-cell winners in [`data/evolved_redesigns_longcovid_primary_22survivors.csv`](../data/evolved_redesigns_longcovid_primary_22survivors.csv): `alveolar cells type 2` **Chlophedianol analog** `+6.04, QED 0.91, stress -3.26`; `myonuclei` **Phenylephrine analog** `+8.01, QED 0.78, SA 2.83, death -0.38`; `pdcs` **Trihexyphenidyl analog** `+5.35, Δ3c +2.61, QED 0.72, stress -0.58`; `mast cells` **Meloxicam analog** `+6.80, QED 0.78, SA 2.73, stress -1.55`.)*

---

## 4. Honest Scientific Caveats & Model Blind Spots

1. **Primary-Cell OOD Fidelity:** Because `google/cellgemma-e4b` was trained primarily on cancer-line perturbation transcriptomics (`Tahoe-100M`), Human Protein Atlas primary human cells are out-of-distribution baselines. Prior multi-angle OOD checks confirm that the model preserves coarse rankings (`Top-8 vs Bottom-8 AUROC = 0.88–0.91`) and core glucocorticoid/stress/metabolic biology (`Dexamethasone 0.83`, `Bortezomib 0.96`, `Metformin #2/6`) on primary human cells, and 180 zero-shot clinical-trial benchmark evaluations here show strong compartment alignment (`Fluvoxamine`, `Metformin`, `Pentoxifylline`, `Pioglitazone`, `Maraviroc`, `Doxycycline`). Still, every lead requires wet-lab primary-cell confirmation.
2. **Known Drug-OOD Blind Spots:** Mechanisms absent from resting cancer-line training data — specifically **JAK1/2 interferon blockade (`Baricitinib`)** and **statin SREBP2 feedback (`Simvastatin`)** — remain under-predicted even on primary human cells (visible directly in [`data/benchmarks_longcovid_primary_clinical_trials.csv`](../data/benchmarks_longcovid_primary_clinical_trials.csv)). Pair these findings with a cytokine-stimulated primary PBMC perturbation model (e.g., Parse-10M) for JAK/STAT pathways.
3. **Synthetic LC-State Baseline:** Spiking published Long-COVID disease genes into real HPA healthy primary human cells is a substantial step closer to patient physiology than resting cancer lines, and the logical next validation step is feeding **raw public PASC patient single-cell RNA-seq profiles** directly into `Source:` alongside wet-lab primary PBMC, iPSC-microglia, and HUVEC endothelial assays.

---

## 5. Reproducible Public Data & Verification Index

- **27 HPA Primary Human Cell Baselines & Per-Cell Median Calibration:** [`data/primary_cells_longcovid_27_reference.csv`](../data/primary_cells_longcovid_27_reference.csv)
- **Exact 9-Endotype Gene Signatures & Penalty Weights:** [`data/disease_signatures_reference.csv`](../data/disease_signatures_reference.csv)
- **List 1 — 108 Evaluated Off-Patent Generics (Route & Chronic-Safety Curated):** [`data/generics_longcovid_primary_9endotypes.csv`](../data/generics_longcovid_primary_9endotypes.csv) · [`.json`](../data/generics_longcovid_primary_9endotypes.json)
- **List 1 — 180 Zero-Shot Clinical-Trial Benchmark Evaluations (20 Drugs × 9 Endotypes):** [`data/benchmarks_longcovid_primary_clinical_trials.csv`](../data/benchmarks_longcovid_primary_clinical_trials.csv) · [`.json`](../data/benchmarks_longcovid_primary_clinical_trials.json)
- **List 2 — SEPARATE 22 Verified Theoretical Evolved Blueprints:** [`data/evolved_redesigns_longcovid_primary_22survivors.csv`](../data/evolved_redesigns_longcovid_primary_22survivors.csv) · [`.json`](../data/evolved_redesigns_longcovid_primary_22survivors.json)
- **Stock Hugging Face Single-Drug Verification Script:** [`scripts/verify_single_drug.py`](../scripts/verify_single_drug.py) *(supports `--hpa-tsv`, `--hpa-cell-type`, and `--lc-state` to reproduce any score directly on unmodified `google/cellgemma-e4b`)*
- **Figures:** [`figures/longcovid_primary_27cell_gains.png`](../figures/longcovid_primary_27cell_gains.png) · [`figures/longcovid_primary_top6_before_after.png`](../figures/longcovid_primary_top6_before_after.png)
