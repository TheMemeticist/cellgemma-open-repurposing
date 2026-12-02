# Literature Novelty & Prior-Art Audit

Before publishing this shortlist, every generic/off-patent candidate was checked against published biomedical literature (PubMed, oncology journals, and clinical trial records) to separate **genuinely novel *in silico* hypotheses** from **known prior art / model validation**.

## Classification Legend
- 🟢 **Novel *in silico*:** No published experimental paper demonstrates this compound driving this specific target/program.
- 🟡 **Distinct Novel Framing:** The drug has prior oncology/immune literature, but for a different cancer type, mechanism, or opposite checkpoint direction.
- 🔵 **Known Prior Art (Positive Validation):** The core drug-to-immune relationship has been previously tested in humans or preclinical oncology — included transparently as independent confirmation that `cellgemma-e4b` recovers real biology from raw chemistry.

---

## Candidate-by-Candidate Audit

| Candidate | Target Program | Verdict | Summary of Existing Literature |
| :--- | :--- | :---: | :--- |
| **Mephenesin** | GPNMB CAR-T | 🟢 **Novel** | Centrally acting generic muscle relaxant; occasionally appears in broad repurposing library screens (e.g. exosome modulation), but **no published paper links mephenesin to GPNMB induction or CAR-T sensitization**. |
| **Zaprinast** | GPNMB CAR-T | 🟢 **Novel** | Historical PDE5 inhibitor / GPR35 agonist (scaffold blueprint for sildenafil). PDE5 inhibitors have been studied broadly in GBM/NSCLC cytotoxicity, but **never linked to GPNMB upregulation or CAR-T target induction**. |
| **Simvastatin** | GPNMB CAR-T | 🟢 **Novel (mechanistically plausible)** | Widely studied for anti-cancer/metabolic effects, and separately mentioned alongside GPNMB in Parkinson's CSF biomarker cohorts. **No oncology paper demonstrates simvastatin inducing surface GPNMB to sensitize tumors to CAR-T/ADC therapy**, though mevalonate blockade → TFEB/MITF → GPNMB provides strong biological plausibility. |
| **Parecoxib Sodium** | GPNMB CAR-T | 🟢 **Novel** | Off-patent COX-2 prodrug; **no published link to GPNMB upregulation**. |
| **Ibacitabine** | MHC-I (No PD-L1) | 🟢 **Novel** | Historical topical antiviral nucleoside (`5-iodo-2'-deoxycytidine`); **virtually zero published studies pairing ibacitabine with tumor MHC-I induction or checkpoint immunotherapy**. |
| **Meloxicam** | MHC-I (No PD-L1) | 🟡 **Distinct Framing** | Prior hepatocellular carcinoma (HCC) papers studied meloxicam modulating the `miR-200 / PD-L1` axis (reporting altered/upregulated PD-L1). CellGemma predicts **MHC-I antigen-presentation upregulation with *suppressed* PD-L1 (`-0.49`) in lung adenocarcinoma (A549)** — a specific, testable divergence. |
| **Monobenzone** | MHC-I (No PD-L1) | 🔵 **Known Prior Art (Melanoma)** | Previously trialed in **melanoma immunotherapy** to induce tyrosinase-mediated oxidative stress and **CD8⁺ T-cell anti-tumor immunity**. Included transparently as strong zero-shot validation of the model; novel only if active in non-melanoma A549 lung cells. |
| **Sulforaphane** | MHC-I (No PD-L1) | 🟢 **Novel (A549 MHC-I)** | Extensively studied dietary NRF2/HDAC modulator; specific A549 MHC-I presentation profile warrants head-to-head testing. |
| **Abiraterone Acetate** | MYC Suppression | 🟢 **Novel (Lung A549)** | Generic prostate-cancer CYP17A1 inhibitor (since Oct 2018); previously tested in irradiated A549 for anti-angiogenesis (VEGF). In prostate cancer, MYC is studied as a *resistance* driver to abiraterone — **direct low-UPR MYC-network suppression in lung adenocarcinoma (A549) is novel**. |
| **Phenylephrine** | MYC Suppression | 🟢 **Novel** | Common OTC generic α1-agonist; **no published link to selective MYC suppression**. |
| **Methylthiouracil** | MYC Suppression | 🟢 **Novel** | Historical off-patent antithyroid agent; **no published link to MYC suppression**. |
| **Aprepitant** | MYC Suppression | 🟢 **Novel (MYC network)** | Generic NK1R antagonist studied broadly for anti-cancer signaling; selective low-UPR MYC-network suppression in A549 is testable. |
| **Pelretin** | Trop-2 (`TACSTD2`) | 🟢 **Novel** | Historical retinoid derivative; **no published link to `TACSTD2`/Trop-2 induction**. |
| **Ticagrelor** | Trop-2 (`TACSTD2`) | 🟢 **Novel** | Generic P2Y12 antiplatelet explored for cancer-associated thrombosis (TICONC); **no published link to `TACSTD2`/Trop-2 upregulation**. |
| **Misoprostol** | Trop-2 (`TACSTD2`) | 🟢 **Novel** | Generic prostaglandin E1 analog; **no published link to `TACSTD2`/Trop-2 sensitization**. |

---

## Explicitly Excluded for IP Hygiene
The following high-scoring candidates from the broader 12,136-compound screen were **intentionally excluded** from this generic-only repository because of active patents or branded/regional exclusivity:
- **Vadadustat (`Vafseo`)** — FDA-approved March 2024 (Akebia Therapeutics); core U.S. patents run through June 2027, FDA NCE exclusivity through March 2029.
- **Sipagladenant** — Clinical-stage investigational asset with active pharmaceutical sponsorship.
- **Indacaterol Maleate** — Regional branded/patent nuances in several jurisdictions.
