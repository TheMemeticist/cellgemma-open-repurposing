# CellGemma Open Repurposing — Verified Generic Candidates

> **License: [CC BY 4.0](LICENSE) — Free for any use (commercial or non-commercial) with attribution.**
> **Preclinical Research & *In Silico* Hypothesis Generation Only:**
> All results in this repository are **computer-simulated predictions** generated using Google DeepMind's open-weights virtual cell model ([`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b), Apache 2.0) and public-domain generic drug structures. They are **not** medical advice or proven clinical treatments. Every candidate requires independent wet-lab validation (*in vitro* assays, dose-response, PK/ADMET, and clinical testing).

## What This Repo Is (Plain English)

Cancer cells often resist modern immunotherapies in three ways:
1. **Going invisible to T cells** — turning off their cellular "ID badge" (**MHC-I**) or raising a "don't attack me" shield (**PD-L1**).
2. **Hiding from targeted therapies** — shutting off surface "bullseyes" (**GPNMB**, **Trop-2**) so engineered CAR-T cells or ADCs cannot see them.
3. **Flooring their growth switch** — activating the notoriously hard-to-drug **MYC** oncogene network.

Using Google DeepMind's open-weights virtual cell simulator (`google/cellgemma-e4b`), we screened **12,136 clinical small molecules across 10 diverse lung adenocarcinoma (`A549`) single-cell baselines (`123,376` total simulations)**, then confirmed surviving top hits with multi-cell exact scoring, dose-response, and anonymized-SMILES faithfulness checks.

**Strict IP-Safe Generic-Only Policy:** To keep this repository completely open-science friendly and free of commercial patent entanglement, this repo **includes only off-patent / generic and historical off-patent compounds** (explicitly excluding patented clinical drugs such as *Vadadustat* and *Sipagladenant*, and excluding novel evolved analog structures). Every included candidate has been **literature-audited** to distinguish genuinely novel *in silico* hypotheses from known prior art.

---

## Top Verified Generic Candidates

Full machine-readable tables: [`data/top_generic_candidates.csv`](data/top_generic_candidates.csv) · [`data/top_generic_candidates.json`](data/top_generic_candidates.json)
Full prior-art check: [`docs/NOVELTY_AUDIT.md`](docs/NOVELTY_AUDIT.md)

### 1. GPNMB CAR-T Antigen Sensitization *(Turn ON `GPNMB` from `0.00` baseline, low UPR stress)*
| Compound | Status | Net Score | UPR Stress | Cells + | Novelty Audit |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Mephenesin** | Ph4 FDA Generic | **`+14.48`** | `2.22` | `10/10` | 🟢 **Novel *in silico*** *(active at `0.05 µM`, `anon 0.990`)* |
| **Zaprinast** | Ph2 Historical Off-Patent | **`+12.23`** | `4.62` | `10/10` | 🟢 **Novel *in silico*** *(no prior GPNMB/CAR-T link)* |
| **Simvastatin** | Ph4 FDA Generic (2006) | **`+9.04`** | `2.63` | `3/3` | 🟢 **Novel *in silico*** *(peaks `0.1 µM`; plausible mevalonate→TFEB→GPNMB axis)* |
| **Parecoxib Sodium** | Ph4 Off-Patent | **`+6.08`** | `3.05` | `10/10` | 🟢 **Novel *in silico*** |

### 2. MHC-I Antigen Presentation without PD-L1 Escape *(Boost `HLA-A/B/C, B2M, TAP1/2`, penalize `CD274`)*
| Compound | Status | Net Score | UPR / PD-L1 | Cells + | Novelty Audit |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Ibacitabine** | Ph2 Historical Off-Patent | **`+11.92`** | `1.84` / `-0.50` | Exact verified | 🟢 **Novel *in silico*** *(antiviral nucleoside; no prior MHC-I oncology link)* |
| **Meloxicam** | Ph4 FDA Generic (~2006) | **`+8.28`** | `1.82` / **`-0.49`** | `3/3` | 🟡 **Distinct novel framing** *(prior HCC papers reported altered/upregulated PD-L1; predicts MHC-I UP + PD-L1 DOWN in A549)* |
| **Monobenzone** | Ph4 FDA Generic | **`+8.06`** | `5.31` / **`-2.51`** | `10/10` | 🔵 **Known melanoma prior art** *(clinical melanoma CD8⁺ T-cell validation; novel only in non-melanoma A549)* |
| **Sulforaphane** | Ph3 Natural Off-Patent | **`+5.20`** | `6.55` / `+3.69` | `10/10` | 🟢 **Novel A549 MHC-I profile** |

### 3. Selective MYC Oncogenic Program Suppression *(Suppress `MYC` network, low UPR stress)*
| Compound | Status | Net Score | UPR Stress | Cells + | Novelty Audit |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Abiraterone Acetate** | Ph4 FDA Generic (2018) | **`+8.76`** | **`0.80`** | `10/10` | 🟢 **Novel in lung A549** *(prostate literature studies MYC as resistance; direct A549 MYC suppression is novel)* |
| **Phenylephrine** | Ph4 FDA Generic (OTC) | **`+4.99`** | **`-2.03`** | `10/10` | 🟢 **Novel *in silico*** *(actively lowers UPR stress)* |
| **Methylthiouracil** | Ph2 Historical Off-Patent | **`+3.45`** | `3.17` | `10/10` | 🟢 **Novel *in silico*** |
| **Aprepitant** | Ph4 FDA Generic | **`+3.20`** | `2.16` | `10/10` | 🟢 **Novel A549 MYC-network profile** |

### 4. Trop-2 (`TACSTD2`) ADC Sensitization *(Turn ON `TACSTD2` from `0.00` baseline)*
| Compound | Status | Net Score | UPR Stress | Cells + | Novelty Audit |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Pelretin** | Ph2 Historical Off-Patent | **`+4.83`** | `5.52` | `10/10` | 🟢 **Novel *in silico*** |
| **Ticagrelor** | Ph4 FDA Generic | **`+4.49`** | `5.88` | `10/10` | 🟢 **Novel *in silico*** *(no prior Trop-2/TACSTD2 link)* |
| **Misoprostol** | Ph4 FDA Generic | **`+2.69`** | `5.53` | `10/10` | 🟢 **Novel *in silico*** |

---

## Suggested Wet-Lab Starter Panel (For Academic / Open-Science Labs)

A low-cost 8-compound head-to-head *in vitro* screen in **A549** (plus 1–2 non-A549 solid tumor lines) across clinically matched free concentrations (`0.05 / 0.5 / 5.0 µM`, with `Simvastatin` titrated down to `10–100 nM`):
- **GPNMB flow cytometry / RT-qPCR:** `Mephenesin`, `Zaprinast`, `Simvastatin`
- **MHC-I + PD-L1 flow cytometry (HLA-A/B/C, B2M, CD274 + viability):** `Ibacitabine`, `Meloxicam`, `Monobenzone` (positive benchmark)
- **MYC network RT-qPCR (`MYC`, `ODC1`, `LDHA`, `DDIT3` stress control):** `Abiraterone Acetate`, `Phenylephrine`

---

## Repository Contents

- [`data/top_generic_candidates.csv`](data/top_generic_candidates.csv) — Clean CSV of all 15 verified generic/off-patent hits with canonical aromatic SMILES.
- [`data/top_generic_candidates.json`](data/top_generic_candidates.json) — Structured JSON with full provenance and novelty notes.
- [`docs/NOVELTY_AUDIT.md`](docs/NOVELTY_AUDIT.md) — Detailed literature prior-art verification for every candidate.
- [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) — Plain-English summary of the screening protocol, gene signatures, and verification guards.
- [`LICENSE`](LICENSE) — Creative Commons Attribution 4.0 International (**CC BY 4.0** — free for any use with attribution).
