#!/usr/bin/env python3
"""Minimal, 100% stock Hugging Face single-drug verification script for google/cellgemma-e4b.

Reproduces any single drug's perturbation score from this repository using ONLY unmodified
`transformers.AutoModelForCausalLM` and official CellGemma prompt formatting—with zero
custom kernels or inference modifications.

Example usage:
  python scripts/verify_single_drug.py \
    --model google/cellgemma-e4b \
    --program GPNMB_CART \
    --drug "Mephenesin" \
    --smiles "Cc1ccccc1OCC(O)CO" \
    --conc 0.5

  # Compare Furosemide vs Bumetanide on a DepMap cell line (requires Broad DepMap 24Q4 CSV):
  python scripts/verify_single_drug.py \
    --model google/cellgemma-e4b \
    --depmap-csv OmicsExpressionProteinCodingGenesTPMLogp1.csv \
    --depmap-id ACH-000601 \
    --program ADULT_PDAC \
    --drug "Furosemide" \
    --smiles "NS(=O)(=O)c1cc(C(=O)O)c(NCc2ccco2)cc1Cl"

  # Verify a Non-Cancer Primary Human Long-COVID prediction (requires Human Protein Atlas rna_single_cell_type.tsv):
  python scripts/verify_single_drug.py \
    --model google/cellgemma-e4b \
    --hpa-tsv rna_single_cell_type.tsv \
    --hpa-cell-type "macrophages" \
    --lc-state \
    --program LC_IFN_MYELOID \
    --drug "Compound_X" \
    --smiles "CNC1(c2ccccc2Cc2cccc(C)n2)CCCCC1"
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

_SMILES_HEAVY_ATOM_RE = re.compile(
    r"Cl|Br|Si|Na|Ca|Mg|Zn|Fe|Bi|Al|Li|Se|As|Pt|Au|Ag|Gd|Ba|Sr|Mn|Cu|Co|Ni|Ti|Zr|Hg|Pb|Sn|Sb|Te|[BCNOPSFIbcnops]"
)
_SMILES_CARBON_RE = re.compile(r"c|C(?![laoudsefrn])")

# Uncharged, stereochemistry-free canonical SMILES for common pharmaceutical counterions.
# Matching after RDKit Uncharger() + isomericSmiles=False catches charged/protonated/isomeric
# salt forms (e.g. Choline Bitartrate, Dextroamphetamine Saccharate, Isometheptene Mucate,
# Hydroxyzine Pamoate, Tafamidis Meglumine) without fragile substring heuristics.
_COMMON_COUNTERION_FLAT_SMILES = frozenset({
    # Large organic counterions that can exceed active parents in heavy-atom count
    "O=C(O)c1cc2ccccc2c(Cc2c(O)c(C(=O)O)cc3ccccc23)c1O",  # pamoic / embonic acid
    "O=C(O)C(O)C(O)C(O)C(O)C(=O)O",  # mucic / saccharic / glucaric acid
    "O=C(O)C(O)C(O)C(O)C(O)CO",  # gluconic acid
    "O=C(O)C(O)C(O)C(O)C(O)C(O)CO",  # glucoheptonic / gluceptic acid
    "O=C(O)C(O)C(O)C(OC1OC(CO)C(O)C(O)C1O)C(O)CO",  # lactobionic acid
    "O=C(O)c1ccc2ccccc2c1O",  # xinafoic acid (1-hydroxy-2-naphthoate)
    "CCCCCCCCCCCCOS(=O)(=O)O",  # lauryl sulfate (estolate)
    # Common organic salt counterions
    "O=C(O)C(O)C(O)C(=O)O",  # tartaric acid
    "O=C(O)CC(O)(CC(=O)O)C(=O)O",  # citric acid
    "CNCC(O)C(O)C(O)C(O)CO",  # meglumine
    "CS(=O)(=O)O",  # methanesulfonic acid (mesylate)
    "Cc1ccc(S(=O)(=O)O)cc1",  # p-toluenesulfonic acid (tosylate)
    "O=S(=O)(O)c1ccccc1",  # benzenesulfonic acid (besylate)
    "CCS(=O)(=O)O",  # ethanesulfonic acid (esylate)
    "O=S(=O)(O)CCO",  # isethionic acid (isethionate)
    "O=S(=O)(O)CCS(=O)(=O)O",  # 1,2-ethanedisulfonic acid (edisylate)
    "O=S(=O)(O)c1ccc2ccccc2c1",  # 2-naphthalenesulfonic acid (napsylate)
    "CC1(C)C2CCC1(CS(=O)(=O)O)C(=O)C2",  # camphorsulfonic acid (camsylate)
    "O=C(O)CCC(=O)O",  # succinic acid
    "O=C(O)C=CC(=O)O",  # fumaric / maleic acid
    "O=C(O)CC(O)C(=O)O",  # malic acid
    "CC(O)C(=O)O",  # lactic acid
    "O=C(O)C(=O)O",  # oxalic acid
    "O=C(O)CC(=O)O",  # malonic acid
    "O=C(O)CCCCC(=O)O",  # adipic acid
    "CC(=O)O",  # acetic acid
    # Inorganic counterions, acids, halides, water, metal ions
    "O=S(=O)(O)O",
    "O=P(O)(O)O",
    "Cl",
    "Br",
    "I",
    "F",
    "O",
    "[Cl-]",
    "[Br-]",
    "[I-]",
    "[Na+]",
    "[K+]",
    "[Li+]",
    "[Ca+2]",
    "[Mg+2]",
    "[Zn+2]",
})

# Fallback lookup (stereo-bearing + uncharged canonical strings) when RDKit is absent.
_FALLBACK_COUNTERION_SMILES = _COMMON_COUNTERION_FLAT_SMILES | frozenset({
    "O=C([O-])c1cc2ccccc2c(Cc2c(O)c(C(=O)[O-])cc3ccccc23)c1O",
    "O=C(O)[C@H](O)[C@@H](O)C(=O)O",
    "O=C(O)[C@@H](O)[C@H](O)C(=O)O",
    "O=C([O-])[C@H](O)[C@@H](O)C(=O)O",
    "O=C([O-])C(O)C(O)C(=O)O",
    "CNC[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO",
    "CNC[C@@H](O)[C@H](O)[C@@H](O)[C@@H](O)CO",
    "O=C(O)/C=C/C(=O)O",
    "O=C(O)/C=C\\C(=O)O",
})

_PURE_EXCIPIENT_FLAT_SMILES = {
    "CNCC(O)C(O)C(O)C(O)CO": "Meglumine",
    "O=C(O)CC(O)(CC(=O)O)C(=O)O": "Citric Acid",
    "O=C(O)C(O)C(O)C(=O)O": "Tartaric Acid",
    "O=C(O)c1cc2ccccc2c(Cc2c(O)c(C(=O)O)cc3ccccc23)c1O": "Pamoic Acid",
}


def _flat_uncharged_smiles(mol) -> str:
    """Return uncharged, stereochemistry-free canonical SMILES for counterion/excipient matching."""
    from rdkit import Chem
    try:
        from rdkit.Chem.MolStandardize import rdMolStandardize
        mol = rdMolStandardize.Uncharger().uncharge(mol)
    except Exception:
        pass
    return Chem.MolToSmiles(mol, canonical=True, isomericSmiles=False, kekuleSmiles=False)


def detect_pure_excipient(smiles: str):
    """Return excipient name if query SMILES is a standalone counterion/excipient, else None."""
    s = smiles.strip()
    try:
        from rdkit import Chem
        mol = Chem.MolFromSmiles(s)
        if mol is not None:
            return _PURE_EXCIPIENT_FLAT_SMILES.get(_flat_uncharged_smiles(mol))
    except Exception:
        pass
    flat = re.sub(r"\[C@+H\]", "C", s).replace("/", "").replace("\\", "")
    return _PURE_EXCIPIENT_FLAT_SMILES.get(s) or _PURE_EXCIPIENT_FLAT_SMILES.get(flat)


def _has_organic_carbon_regex(smiles: str) -> bool:
    """Check whether a SMILES fragment contains carbon without misclassifying Cl/Ca/Cu/Co/Cs."""
    return bool(_SMILES_CARBON_RE.search(smiles))


def _count_smiles_heavy_atoms(smiles: str) -> int:
    """Approximate heavy-atom count for a SMILES fragment without requiring RDKit."""
    return len(_SMILES_HEAVY_ATOM_RE.findall(smiles))


def strip_salt_parent_smiles(smiles: str) -> str:
    """Return the active parent fragment from a multi-fragment salt SMILES.

    Filters out known organic/inorganic counterions (including charged ions and
    large counterions such as pamoic, mucic, saccharic, or gluconic acid that
    can exceed the active drug in heavy-atom count) before selecting the largest
    organic heavy-atom fragment. Uses RDKit when available and falls back to
    regex-based carbon and heavy-atom counting otherwise.
    """
    smiles = smiles.strip()
    if "." not in smiles:
        return smiles
    try:
        from rdkit import Chem
        from rdkit.Chem import Descriptors

        mol = Chem.MolFromSmiles(smiles)
        if mol is not None:
            frags = Chem.GetMolFrags(mol, asMols=True, sanitizeFrags=True)
            if frags:
                canon_frags = []
                for f in frags:
                    canon_sm = Chem.MolToSmiles(f, canonical=True, kekuleSmiles=False)
                    flat_sm = _flat_uncharged_smiles(f)
                    has_c = any(a.GetAtomicNum() == 6 for a in f.GetAtoms())
                    is_ci = (not has_c) or (flat_sm in _COMMON_COUNTERION_FLAT_SMILES)
                    canon_frags.append((f, canon_sm, has_c, is_ci))
                non_ci = [item for item in canon_frags if not item[3]]
                pool = non_ci if non_ci else canon_frags
                parent = max(
                    pool,
                    key=lambda item: (
                        1 if item[2] else 0,
                        item[0].GetNumHeavyAtoms(),
                        Descriptors.MolWt(item[0]),
                    ),
                )
                return parent[1]
    except Exception:
        pass
    frags = [f for f in smiles.split(".") if f]
    non_ci = [f for f in frags if f not in _FALLBACK_COUNTERION_SMILES and _has_organic_carbon_regex(f)]
    pool = non_ci if non_ci else frags
    return max(
        pool,
        key=lambda f: (1 if _has_organic_carbon_regex(f) else 0, _count_smiles_heavy_atoms(f), len(f)),
    )

PREAMBLE = (
    "Examine how the single-cell sample, captured in 'Source:', responds "
    "transcriptionally to the perturbation under the stated experimental "
    "conditions. You are given the dataset-wide average prediction in 'Mean "
    "Global prediction:' and you need to predict the residual from that mean "
    "to the true final expression."
)
DMSO_SMILES = "CS(=O)C"


DEFAULT_STRESS_GENES = (
    "HSPA1A HSPA1B HSPA5 HSPA6 HSP90AA1 HSPH1 DNAJB1 BAG3 DDIT3 ATF3 ATF4 GDF15 SQSTM1 HMOX1"
)


def load_signature(sig_csv: Path, program_id: str) -> dict:
    with sig_csv.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["program_id"] == program_id:
                return row
    dim_csv = sig_csv.parent / "dimensions_18_signatures_reference.csv"
    if dim_csv.exists():
        with dim_csv.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row["dimension_id"] == program_id:
                    return {
                        "program_id": row["dimension_id"],
                        "title": row["title"],
                        "up_genes": row["up_genes"].replace(";", " "),
                        "dn_genes": row["dn_genes"].replace(";", " "),
                        "stress_genes": DEFAULT_STRESS_GENES,
                        "stress_weight": row["stress_weight"],
                        "escape_genes": "",
                        "escape_weight": "0.0",
                        "cytotoxicity_genes": "",
                        "cytotoxicity_weight": "0.0",
                    }
    raise KeyError(f"Program '{program_id}' not found in {sig_csv} or {dim_csv}")


def top_k_list(vec: np.ndarray, genes: list, k: int = 1000) -> str:
    order = np.argsort(vec)[::-1]
    return " ".join([genes[i] for i in order if vec[i] > 0][:k])


def build_canonical_prompt(drug_name: str, smiles: str, conc_um: float, src_str: str, mg_str: str) -> str:
    pert = f"Drug name: {drug_name}\nDrug SMILES: {smiles}\nConcentration: {conc_um} uM"
    body = f"{PREAMBLE}\n\n{pert}\n\nSource: {src_str}\n\nMean Global prediction: {mg_str}\nTarget: "
    return f"<bos><|turn>user\n{body}<turn|>\n<|turn>model\n"


def load_baseline_strings(
    model_path: Path,
    depmap_csv: str,
    depmap_id: str,
    tahoe_cell_idx: int,
    hpa_tsv: str = "",
    hpa_cell_type: str = "",
    lc_state: bool = False,
    sig: dict = None,
):
    ctrl_all = json.loads((model_path / "controls_sample.json").read_text(encoding="utf-8"))["tahoe"]
    genes = [g.upper() for g in ctrl_all["genes"]]
    g2i = {g: i for i, g in enumerate(genes)}
    mean_d = {
        k.upper(): float(v)
        for k, v in json.loads((model_path / "decoders/tahoe/mean_delta_global.json").read_text(encoding="utf-8")).items()
    }
    mean_vec = np.array([mean_d[g] for g in genes], dtype=np.float32)

    if hpa_tsv and hpa_cell_type:
        vec = np.zeros(len(genes), dtype=np.float32)
        target_ct = hpa_cell_type.strip().lower()
        found = False
        with open(hpa_tsv, "r", encoding="utf-8") as f:
            r = csv.reader(f, delimiter="\t")
            next(r)
            for row in r:
                if len(row) < 4:
                    continue
                if row[2].strip().lower() != target_ct:
                    continue
                found = True
                g = row[1].strip().upper()
                if g in g2i:
                    try:
                        ncpm = float(row[3])
                    except ValueError:
                        continue
                    vec[g2i[g]] = np.log2(1.0 + max(0.0, ncpm))
        if not found:
            raise KeyError(f"HPA cell type '{hpa_cell_type}' not found in {hpa_tsv}")
        if lc_state and sig is not None:
            nz = vec[vec > 0]
            p99 = float(np.percentile(nz, 99.0)) if len(nz) > 0 else 8.0
            p95 = float(np.percentile(nz, 95.0)) if len(nz) > 0 else 6.0
            dn_genes = sig["dn_genes"].split()
            up_genes = sig["up_genes"].split()
            for rank_i, g in enumerate(dn_genes):
                if g in g2i:
                    gi = g2i[g]
                    vec[gi] = max(vec[gi] + 3.5, p95 + 1.5 + (p99 - p95) * (1.0 - rank_i / max(1, len(dn_genes))))
            for g in up_genes:
                if g in g2i:
                    vec[g2i[g]] = max(0.0, vec[g2i[g]] * 0.15)
    elif depmap_csv and depmap_id:
        vec = np.zeros(len(genes), dtype=np.float32)
        found = False
        with open(depmap_csv, "r", encoding="utf-8") as f:
            header = next(csv.reader([f.readline()]))
            col_map = [(ci, g2i[c.split(" ")[0].strip().upper()]) for ci, c in enumerate(header[1:], 1) if c.split(" ")[0].strip().upper() in g2i]
            for line in f:
                mid = line.split(",", 1)[0].strip().strip('"')
                if mid == depmap_id:
                    parts = line.rstrip("\n").split(",")
                    for ci, gi in col_map:
                        if parts[ci]:
                            vec[gi] = float(parts[ci])
                    found = True
                    break
        if not found:
            raise KeyError(f"DepMap ID '{depmap_id}' not found in {depmap_csv}")
    else:
        vec = np.array(ctrl_all["cells"][tahoe_cell_idx]["expression"], dtype=np.float32)

    baseline = np.maximum(0.0, vec + mean_vec)
    return genes, g2i, top_k_list(vec, genes, 1000), top_k_list(baseline, genes, 1000)


@torch.inference_mode()
def score_one_stock_hf(model, tokenizer, tok_ids, plus_id, minus_id, prompt: str):
    ids = tokenizer.encode(prompt, add_special_tokens=False)
    dev = next(model.parameters()).device
    t_u = torch.tensor([ids + [plus_id]], dtype=torch.long, device=dev)
    t_d = torch.tensor([ids + [minus_id]], dtype=torch.long, device=dev)
    lu = torch.log_softmax(model(input_ids=t_u, use_cache=False).logits[0, -1, :].float(), dim=-1)[tok_ids].cpu().numpy()
    ld = torch.log_softmax(model(input_ids=t_d, use_cache=False).logits[0, -1, :].float(), dim=-1)[tok_ids].cpu().numpy()
    return lu, ld


def main():
    p = argparse.ArgumentParser(description="Verify any single drug score using unmodified stock google/cellgemma-e4b.")
    p.add_argument("--model", required=True, help="Local path to downloaded google/cellgemma-e4b weights directory")
    p.add_argument("--program", required=True, help="Program ID from data/disease_signatures_reference.csv")
    p.add_argument("--drug", required=True, help="Drug name (or 'Compound_X' for blind chemical check)")
    p.add_argument("--smiles", required=True, help="RDKit canonical aromatic SMILES string")
    p.add_argument(
        "--strip-salt",
        action="store_true",
        help="Strip salt counterions from multi-fragment SMILES by largest heavy-atom fragment (RDKit or heavy-atom fallback)",
    )
    p.add_argument("--conc", type=float, default=0.5, help="Concentration in uM (default: 0.5)")
    p.add_argument("--depmap-csv", default="", help="Optional path to Broad DepMap OmicsExpressionProteinCodingGenesTPMLogp1.csv")
    p.add_argument("--depmap-id", default="", help="DepMap Model ID (e.g. ACH-000601 for PANC-1)")
    p.add_argument("--hpa-tsv", default="", help="Optional path to Human Protein Atlas rna_single_cell_type.tsv")
    p.add_argument("--hpa-cell-type", default="", help="HPA primary human cell type (e.g. 'macrophages', 'vascular endothelial cells')")
    p.add_argument("--lc-state", action="store_true", help="Apply active Long-COVID transcriptional state perturbation to HPA baseline")
    p.add_argument("--tahoe-cell-idx", type=int, default=0, help="Fallback Tahoe A549 cell index if no DepMap/HPA baseline provided")
    p.add_argument(
        "--device",
        choices=["auto", "cuda", "mps", "cpu"],
        default="auto",
        help="Execution device (default: auto; prefers cuda, then mps, then cpu)",
    )
    args = p.parse_args()

    query_smiles = args.smiles.strip()
    if "." in query_smiles:
        if args.strip_salt:
            stripped = strip_salt_parent_smiles(query_smiles)
            print(f"[strip-salt] {query_smiles} -> {stripped}", file=sys.stderr)
            query_smiles = stripped
        else:
            print(
                "[warning] Multi-fragment salt SMILES detected; pass --strip-salt to isolate the active parent fragment.",
                file=sys.stderr,
            )
    excipient_name = detect_pure_excipient(query_smiles)
    if excipient_name:
        print(
            f"[warning] Query SMILES matches pure excipient/counterion ({excipient_name}); verify this is not a leftover salt fragment.",
            file=sys.stderr,
        )

    repo_root = Path(__file__).resolve().parent.parent
    sig = load_signature(repo_root / "data/disease_signatures_reference.csv", args.program)
    model_path = Path(args.model)

    genes, g2i, src_str, mg_str = load_baseline_strings(
        model_path,
        args.depmap_csv,
        args.depmap_id,
        args.tahoe_cell_idx,
        hpa_tsv=args.hpa_tsv,
        hpa_cell_type=args.hpa_cell_type,
        lc_state=args.lc_state,
        sig=sig,
    )
    tokenizer = AutoTokenizer.from_pretrained(str(model_path))
    if args.device == "auto":
        if torch.cuda.is_available():
            device = "cuda"
        elif hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
            device = "mps"
        else:
            device = "cpu"
    else:
        device = args.device

    if device == "cuda":
        dtype = torch.bfloat16
    elif device == "mps":
        # Guard bfloat16 on MPS (requires macOS 14+ & PyTorch >= 2.3); fall back to float32 if unsupported.
        try:
            _ = torch.zeros(1, device="mps", dtype=torch.bfloat16)
            dtype = torch.bfloat16
        except Exception:
            dtype = torch.float32
        print(
            f"[note] Running on Apple MPS ({dtype}); Metal kernels are best-effort and may show minor ULP drift vs CUDA BF16.",
            file=sys.stderr,
        )
    else:
        dtype = torch.float32
    model = AutoModelForCausalLM.from_pretrained(str(model_path), dtype=dtype).to(device).eval()

    tok_ids = torch.tensor([tokenizer.encode(g, add_special_tokens=False)[0] for g in genes], dtype=torch.long, device=device)
    plus_id = tokenizer.encode("+", add_special_tokens=False)[0]
    minus_id = tokenizer.encode("-", add_special_tokens=False)[0]

    du, dd = score_one_stock_hf(model, tokenizer, tok_ids, plus_id, minus_id, build_canonical_prompt("DMSO", DMSO_SMILES, 0.0, src_str, mg_str))
    lu, ld = score_one_stock_hf(model, tokenizer, tok_ids, plus_id, minus_id, build_canonical_prompt(args.drug, query_smiles, args.conc, src_str, mg_str))

    u_sh = (lu - du) - float(np.mean(lu - du))
    d_sh = (ld - dd) - float(np.mean(ld - dd))

    def mean_set(arr, gene_str):
        idxs = [g2i[g] for g in re.split(r"[\s;]+", gene_str.strip()) if g and g in g2i]
        return float(arr[idxs].mean()) if idxs else 0.0

    up_eff = mean_set(u_sh, sig["up_genes"])
    dn_eff = mean_set(d_sh, sig["dn_genes"])
    eff = up_eff + dn_eff
    stress = mean_set(u_sh, sig["stress_genes"])
    esc = mean_set(u_sh, sig["escape_genes"])
    cyto = mean_set(u_sh, sig["cytotoxicity_genes"])
    net = (
        eff
        - float(sig["stress_weight"]) * max(0.0, stress)
        - float(sig["escape_weight"]) * max(0.0, esc)
        - float(sig["cytotoxicity_weight"]) * max(0.0, cyto)
    )

    # Mitochondrial (MT-*) DEG load QC check across balanced top-24 +UP / top-24 -DOWN DEGs
    top24_u = [genes[i] for i in np.argsort(u_sh)[::-1][:24]]
    top24_d = [genes[i] for i in np.argsort(d_sh)[::-1][:24]]
    mt_hits = [f"+{g}" for g in top24_u if g.startswith("MT-")] + [f"-{g}" for g in top24_d if g.startswith("MT-")]
    mt_frac = len(mt_hits) / 48.0

    baseline_label = (
        f"HPA:{args.hpa_cell_type}{' (LC-state)' if args.lc_state else ''}"
        if args.hpa_tsv and args.hpa_cell_type
        else (args.depmap_id or f"Tahoe_A549_cell_{args.tahoe_cell_idx}")
    )
    print(f"Program        : {sig['program_id']} ({sig['title']})")
    print(f"Cell Baseline  : {baseline_label}")
    print(f"Drug / SMILES  : {args.drug} @ {args.conc} uM | {query_smiles}")
    print(f"Target Effect  : {eff:+.3f}  (up={up_eff:+.3f}, dn={dn_eff:+.3f})")
    print(f"UPR Stress     : {stress:+.3f}  (weight={sig['stress_weight']})")
    if sig["escape_genes"]:
        print(f"Escape Penalty : {esc:+.3f}  (weight={sig['escape_weight']})")
    if sig["cytotoxicity_genes"]:
        print(f"Cytotoxicity   : {cyto:+.3f}  (weight={sig['cytotoxicity_weight']})")
    mt_detail = f" [{', '.join(mt_hits)}]" if mt_hits else ""
    print(f"MT-* DEG Load  : {mt_frac * 100:.1f}%  ({len(mt_hits)}/48 balanced DEGs, mt_frac={mt_frac:.4f}){mt_detail}")
    print(f"NET SCORE      : {net:+.3f}")


if __name__ == "__main__":
    main()
