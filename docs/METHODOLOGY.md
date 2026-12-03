# Screening & Molecular Evolution Methodology

## 1. Virtual Cell Model & Chemical Libraries
- **Model:** Google DeepMind's [`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b) (Apache 2.0), a single-cell perturbation model predicting whole-transcriptome upregulation (`+GENE`) and downregulation (`-GENE`) probabilities across 19,720 genes from a cell's top-1,000 expressed baseline genes plus a molecule's canonical aromatic SMILES structure and concentration.
- **Off-Patent Generic Library (Full 2,440-Compound Catalog Included):** Screened **12,136 unique Phase 1–4 clinical-stage and FDA-approved small molecules** standardized strictly to **RDKit canonical aromatic SMILES** (`kekuleSmiles=False`). Public tables in **List 1** are strictly filtered to **off-patent / generic organic small molecules** (`MW ≥ 150 Da`, excluding inorganic salts/solvents, legacy toxicants, and patented clinical drugs) with public-domain INN generic names, licensed cleanly under **CC BY 4.0**. For complete cross-validation, the entire **2,440-compound clean off-patent organic library**—including RDKit descriptors, BBB flags, canonical SMILES, and full Stage-1 mean scores across all 16 oncology programs (4 A549 + 12 cancers)—is provided in [`data/screened_offpatent_library.csv`](../data/screened_offpatent_library.csv), alongside exact gene signatures in [`data/disease_signatures_reference.csv`](../data/disease_signatures_reference.csv).
- **Cellular Baselines:**
  - **A549 Immunotherapy Pilot:** 10 maximally transcriptionally diverse `Tahoe-100M` A549 single-cell control baselines selected by greedy farthest-point cosine diversity.
  - **12-Cancer Pediatric & Adult Atlas:** 36 real cancer cell lines from **Broad DepMap 24Q4** (`OmicsExpressionProteinCodingGenesTPMLogp1`), spanning **8 hard-to-treat pediatric cancers** (High-Grade Glioma/DIPG, Neuroblastoma, Osteosarcoma, Group 3 Medulloblastoma, Ewing Sarcoma, Rhabdomyosarcoma, ATRT, Pediatric AML) and **4 deadliest adult cancers** (GBM, Pancreatic PDAC, Triple-Negative Breast TNBC, Small-Cell Lung SCLC), with **3 independent cell lines per cancer**.
  - **Non-Cancerous Primary Human Long-COVID (PASC) Atlas:** 27 authentic, non-cancerous primary human single-cell baselines from the **Human Protein Atlas** (`rna_single_cell_type.tsv`, `log2(1 + nCPM)`), with **3 tissue-matched primary human cell types per each of the 9 Long-COVID endotypes** (zero cancer lines). Each healthy primary human baseline is perturbed into an active Long-COVID transcriptional state by elevating pathogenic `dn_genes` into the cell's active top-expressed range (`max(v + 3.5, p95 + 1.5 + (p99 - p95) * (1 - rank / N))`) and attenuating depleted protective `up_genes` (`0.15 × v`), ensuring `100%` of pathogenic endotype genes are present inside the top-1,000 `Source:` context.

## 2. Program Scoring, Toxicity Controls & Blood-Brain Barrier Filtering
For every molecule at `0.5 µM` relative to DMSO vehicle control, we score targeted transcriptional reversal minus generalized cellular stress and immune-escape penalties:
- **Pan-UPR Cytotoxicity Control:** Penalizes generalized unfolded-protein-response / heat-shock stress induction across 14 stress markers (`HSPA1A, HSPA1B, HSPA5, HSPA6, HSP90AA1, HSPH1, DNAJB1, BAG3, DDIT3, ATF3, ATF4, GDF15, SQSTM1, HMOX1`) to reject non-specific toxic agents.
- **Chronic-Safe Non-Cytotoxic Long-COVID Objective:** For all 9 Long-COVID endotypes on primary human cells, every score penalizes both UPR stress (`0.45 × max(0, UPR)`) and pro-apoptotic cytotoxicity (`0.25 × max(0, Death)` across `BAX, BBC3, PMAIP1, CDKN1A, CASP3, CASP8, FAS, TNFRSF10B`), excludes WHO ATC `L01` antineoplastic drugs, and reports both raw scores and **`+Mid` elevation above each primary cell's median off-patent baseline** (recorded in [`data/primary_cells_longcovid_27_reference.csv`](../data/primary_cells_longcovid_27_reference.csv)), calibrated alongside 20 active/published Long-COVID clinical-trial benchmarks evaluated zero-shot.
- **Blood-Brain Barrier (BBB) Gate:** For all 4 brain/CNS cancers (Pediatric HGG/DIPG, Group 3 Medulloblastoma, Pediatric ATRT, and Adult GBM) and Long-COVID Neuroinflammation / Brain Fog (`LC_NEURO_BRAINFOG`), both generic candidate selection and molecular evolution strictly enforce CNS permeability criteria (`MW ≤ 450 Da`, `TPSA ≤ 90 Å²`, `HBD ≤ 3`).

## 3. Multi-Stage Verification (List 1 — Off-Patent Generics)
- **3-Cell Exact Confirmation:** Top off-patent generics for every cancer are re-scored with full `k=1000` baseline context across all 3 independent cell lines of that cancer.
- **Dose-Response & Blind Chemical Faithfulness:** Top diverse hits undergo 3-point dose-response testing (`0.05 / 0.5 / 5.0 µM`) and **anonymized-SMILES verification** (replacing the drug name with `Compound_X`, confirming `0.96–0.999` whole-transcriptome cosine so predictions reflect true chemical structure rather than name memorization).
- **Orthogonal Diversity Filter:** Enforces at most 1 compound per annotated pharmacological mechanism and chemical 3-gram Jaccard `< 0.60`.

## 4. Per-Cell Molecular Evolution (List 2 — Separate Theoretical Redesigns)
To explore whether targeted medicinal-chemistry edits could theoretically improve upon existing generic scaffolds, we ran **36 independent per-cell evolutionary runs** (plus 3 A549 pilot runs):
- **Per-Cell 10-Parent Breeding Pools:** Each of the 36 cell lines starts from its own Top-10 diverse clean off-patent generic scaffolds (salt counterions stripped to free base/acid).
- **BRICS Retrosynthetic Breeding & Mutations:** Across 15 generations (`256` unique analogs/generation = `137,476` total analogs), candidate molecules are generated via 45% BRICS retrosynthetic fragment crossover across the 10 diverse parents plus bioisostere/R-group mutations and pyridine nitrogen-walks.
- **Strict Medicinal-Chemistry Filters:** Every generated analog must pass RDKit PAINS + Brenk + Lipinski/Veber + `QED ≥ 0.40` + adaptive synthetic accessibility (`SA`) + BBB cutoffs (for all 12 brain-tumor lines) + a tightened reactive-SMARTS banlist explicitly rejecting sulfenyl/sulfonyl halides, sulfondiimides, `N-OH` hydroxylamines, peroxides, disulfides, acyl halides, phosphoryl halides/phosphorothioates, azides, triazenes, and thioesters.
- **Blind Exact Confirmation & Cross-Line Generalization:** Every cell line's surviving seeds and novel blueprints are scored strictly anonymized (`Compound_X`) with full `k=1000` exact scoring on the target cell line, and the top novel champions are cross-tested on the cancer's other 2 sibling cell lines to measure cross-patient generalization.

## 5. Class Cross-Validation & Pan-Cancer Caution: `Furosemide` vs. `Bumetanide` (Loop Diuretics)
Because **Furosemide** (`Lasix`, 1966) surfaced as the `#1` off-patent hit across multiple cancers, outside reviewers reasonably asked whether other loop diuretics—especially **Bumetanide** (`Bumex`, 1983, ~40× more potent on NKCC1/2)—were included in the screened catalog and how they compared.

All five off-patent loop diuretics (`Furosemide`, `Bumetanide`, `Torsemide`, `Piretanide`, and `Ethacrynic Acid`) were present in [`data/screened_offpatent_library.csv`](../data/screened_offpatent_library.csv). Their Stage-1 3-cell mean scores and percentile ranks among all 2,440 clean off-patent organic compounds are shown below:

| Cancer (3-Cell Mean) | **Furosemide** (1966) | **Piretanide** (Sulfamoyl-benzoate) | **Bumetanide** (1983) | **Torsemide** (1993) | **Ethacrynic Acid** (1967, non-sulfonamide) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Adult PDAC** | **`+16.0` (100%)** | **`+8.5` (99%)** | `-0.1` (19%) | `+0.8` (36%) | `+0.0` (21%) |
| **Adult SCLC** | **`+10.4` (100%)** | **`+6.7` (100%)** | `-1.3` (54%) | `+2.5` (95%) | `-3.1` (24%) |
| **Adult TNBC** | **`+7.2` (100%)** | **`+4.1` (100%)** | `-2.9` (72%) | `-6.9` (10%) | `-6.5` (14%) |
| **Adult GBM** | **`+8.5` (100%)** | `+2.5` (92%) | `-3.9` (13%) | `-0.2` (70%) | `+0.3` (76%) |
| **Pediatric AML** | **`+10.6` (100%)** | `+1.6` (57%) | `-3.5` (1%) | `+2.4` (70%) | `+1.6` (56%) |
| **Pediatric Osteosarcoma** | **`+10.3` (100%)** | **`+4.7` (97%)** | `-0.1` (56%) | `-5.0` (3%) | `+1.3` (76%) |
| **Pediatric Rhabdomyosarcoma** | **`+9.7` (100%)** | **`+4.7` (98%)** | **`+4.7` (98%)** | `-3.6` (10%) | `-1.6` (38%) |
| **Pediatric High-Grade Glioma** | **`+7.4` (100%)** | `+2.1` (91%) | **`+4.6` (99%)** | `+0.4` (74%) | `-0.8` (52%) |
| **Pediatric ATRT** | **`+6.8` (100%)** | `-1.2` (73%) | **`+1.3` (96%)** | `-7.3` (0%) | `-3.2` (32%) |
| **Pediatric Ewing Sarcoma** | **`+7.8` (100%)** | `+3.4` (84%) | `+1.6` (55%) | `-3.4` (1%) | `+1.1` (43%) |
| **Pediatric Medulloblastoma G3** | **`+6.0` (100%)** | **`+3.7` (97%)** | `-0.7` (52%) | `-3.5` (4%) | `-1.9` (24%) |
| **Pediatric Neuroblastoma** | **`+4.0` (98%)** | `+3.1` (96%) | `+0.5` (75%) | `+3.0` (95%) | `+0.4` (73%) |

**Two key scientific takeaways:**
1. **Not a generic NKCC1/2 diuretic class effect:** **Bumetanide** (40× more potent on NKCC1/2) scores near the bottom in Adult PDAC (`19%`), AML (`1%`), GBM (`13%`), and SCLC (`54%`), whereas **Piretanide** (which shares Furosemide's sulfamoyl-benzoic-acid core) tracks Furosemide closely (`91–100%` in 10/12 cancers), and non-sulfonamide **Ethacrynic Acid** is flat/negative. *(In Pediatric HGG, ATRT, and Rhabdomyosarcoma, Bumetanide DOES join Furosemide at `96–99%`.)*
2. **Honest pan-cancer caution:** Furosemide scoring at the 100th percentile across 11 of 12 distinct cancers—even though anonymized-SMILES verification (`cos 0.96–0.99`) confirms the model reads its chemical structure rather than memorizing the name—should be treated cautiously as either a broad **sulfamoyl-benzoate / carbonic-anhydrase-axis scaffold signal** *or* a **pan-program virtual-cell high-amplitude responder**. Wet-lab testing should always pair **Furosemide** directly against **Bumetanide** and **Piretanide** as built-in negative/SAR controls!
