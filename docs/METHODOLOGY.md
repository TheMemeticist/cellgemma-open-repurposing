# Screening & Molecular Evolution Methodology

## 1. Virtual Cell Model & Chemical Libraries
- **Model:** Google DeepMind's [`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b) (Apache 2.0), a single-cell perturbation model predicting whole-transcriptome upregulation (`+GENE`) and downregulation (`-GENE`) probabilities across 19,720 genes from a cell's top-1,000 expressed baseline genes plus a molecule's canonical aromatic SMILES structure and concentration.
- **Off-Patent Generic Library:** Screened **12,136 unique Phase 1–4 clinical-stage and FDA-approved small molecules** standardized strictly to **RDKit canonical aromatic SMILES** (`kekuleSmiles=False`). Public tables in **List 1** are strictly filtered to **off-patent / generic organic small molecules** (`MW ≥ 150 Da`, excluding inorganic salts/solvents and patented clinical drugs) with public-domain INN generic names, licensed cleanly under **CC BY 4.0**.
- **Cellular Baselines:**
  - **A549 Immunotherapy Pilot:** 10 maximally transcriptionally diverse `Tahoe-100M` A549 single-cell control baselines selected by greedy farthest-point cosine diversity.
  - **12-Cancer Pediatric & Adult Atlas:** 36 real cancer cell lines from **Broad DepMap 24Q4** (`OmicsExpressionProteinCodingGenesTPMLogp1`), spanning **8 hard-to-treat pediatric cancers** (High-Grade Glioma/DIPG, Neuroblastoma, Osteosarcoma, Group 3 Medulloblastoma, Ewing Sarcoma, Rhabdomyosarcoma, ATRT, Pediatric AML) and **4 deadliest adult cancers** (GBM, Pancreatic PDAC, Triple-Negative Breast TNBC, Small-Cell Lung SCLC), with **3 independent cell lines per cancer**.

## 2. Program Scoring, Toxicity Controls & Blood-Brain Barrier Filtering
For every molecule at `0.5 µM` relative to DMSO vehicle control, we score targeted transcriptional reversal minus generalized cellular stress and immune-escape penalties:
- **Pan-UPR Cytotoxicity Control:** Penalizes generalized unfolded-protein-response / heat-shock stress induction across 14 stress markers (`HSPA1A, HSPA1B, HSPA5, HSPA6, HSP90AA1, HSPH1, DNAJB1, BAG3, DDIT3, ATF3, ATF4, GDF15, SQSTM1, HMOX1`) to reject non-specific toxic agents.
- **Blood-Brain Barrier (BBB) Gate:** For all 4 brain/CNS cancers (Pediatric HGG/DIPG, Group 3 Medulloblastoma, Pediatric ATRT, and Adult GBM), both generic candidate selection and molecular evolution strictly enforce CNS permeability criteria (`MW ≤ 450 Da`, `TPSA ≤ 90 Å²`, `HBD ≤ 3`).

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
