# Screening Protocol & Verification Methodology

## 1. Virtual Cell Model & Chemical Library
- **Model:** Google DeepMind's [`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b) (Apache 2.0), a single-cell perturbation model trained on public high-throughput screens (`Tahoe-100M`, `K562`). Given a cell's top-1,000 expressed baseline genes plus a drug's canonical aromatic SMILES structure and concentration, it predicts whole-transcriptome upregulation (`+GENE`) and downregulation (`-GENE`) probabilities across 19,720 genes.
- **Compound Library:** **12,136 unique Phase 1–4 clinical-stage and FDA-approved small molecules** standardized strictly to **RDKit canonical aromatic SMILES** (`kekuleSmiles=False`), then filtered in this public release strictly to **off-patent / generic compounds** with public-domain INN generic names and SMILES structures (licensed cleanly under **CC BY 4.0**).
- **Cellular Diversity:** Screened across **10 maximally transcriptionally diverse Tahoe A549 single-cell control baselines** selected by greedy farthest-point cosine diversity.

## 2. Therapeutic Program Scoring & Toxicity Guards
For every compound at `0.5 µM` relative to DMSO vehicle control, we compute mean-centered whole-transcriptome log-probability shifts across four preclinical target programs:

1. **GPNMB CAR-T Sensitization:** Upregulate `GPNMB` (`0.00` baseline across control cells) minus `0.30 × max(0, UPR_stress)`.
2. **MHC-I Antigen Presentation (No PD-L1 Escape):** Upregulate `HLA-A, HLA-B, HLA-C, B2M, TAP1, TAP2, PSMB8, PSMB9, NLRC5` minus `0.35 × max(0, CD274)` minus `0.35 × max(0, UPR_stress)`.
3. **Selective MYC Suppression:** Downregulate `MYC, ODC1, NPM1, NCL, LDHA, PKM, CAD, SRM, NOP56, EIF4E, IMPDH2, FBL, DKC1` minus `0.35 × max(0, UPR_stress)`.
4. **Trop-2 (`TACSTD2`) ADC Sensitization:** Upregulate `TACSTD2` (`0.00` baseline) minus `0.30 × max(0, UPR_stress)`.

**Pan-UPR Cytotoxicity Control:** Penalizes generalized stress-response induction across 14 unfolded-protein-response / heat-shock markers (`HSPA1A, HSPA1B, HSPA5, HSPA6, HSP90AA1, HSPH1, DNAJB1, BAG3, DDIT3, ATF3, ATF4, GDF15, SQSTM1, HMOX1`) to filter out non-specific cytotoxic agents.

## 3. Multi-Stage Verification & Diversity Policy
- **Multi-Cell Exact Confirmation:** Top multi-cell candidates are confirmed with full `k=1000` baseline scoring across 3 diverse cells (`[0, 5, 86]`) to eliminate approximation error.
- **Dose-Response & Chemical Faithfulness:** Top diverse novel candidates undergo 3-point dose testing (`0.05 / 0.5 / 5.0 µM`) and **anonymized-SMILES verification** (replacing the drug name with `Compound_X`, confirming `> 0.95–0.99` whole-transcriptome cosine so predictions reflect true chemical structure rather than name memorization).
- **Orthogonal Diversity Filter:** Enforces at most 1 compound per annotated pharmacological mechanism, transcriptional fingerprint cosine `< 0.65`, and chemical 3-gram Jaccard `< 0.60`.
- **Literature Prior-Art Audit:** Every candidate in this repository was manually checked against published oncology literature (see [`NOVELTY_AUDIT.md`](NOVELTY_AUDIT.md)).
