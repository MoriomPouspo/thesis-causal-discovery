import json
import warnings
import numpy as np
import pandas as pd

# Deprecation FutureWarning ফিল্টার (pgmpy v1.3.0-এর জন্য)
warnings.filterwarnings("ignore", category=FutureWarning, module=r"pgmpy\..*")

try:
    from pgmpy.estimators import HillClimbSearch, BicScore, PC
    BIC_SCORE_CLS = BicScore
except ImportError:
    from pgmpy.estimators import HillClimbSearch, BIC, PC
    BIC_SCORE_CLS = BIC

# === কনফিগারেশন ===
FILE_PATH = "python_data_1year.txt"
N_SAMPLES = 5000
ALPHA = 0.05

SENSORS = [
    "XMEAS(1)", "XMEAS(2)", "XMEAS(4)", "XMEAS(7)", "XMEAS(8)",
    "XMEAS(9)", "XMEAS(11)", "XMEAS(18)", "XMV(9)", "XMV(10)",
]


def load_subset(df: pd.DataFrame, status_val: int, n: int = N_SAMPLES) -> pd.DataFrame:
    missing = [col for col in SENSORS + ["STATUS"] if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    sub = df[df["STATUS"] == status_val][SENSORS].dropna().head(n).copy()
    if len(sub) < n:
        print(f"Warning: STATUS={status_val} has {len(sub)} rows (requested {n}).")
    return sub


def discretize_quantile(df: pd.DataFrame, q: int = 3) -> pd.DataFrame:
    out = pd.DataFrame(index=df.index)
    for col in df.columns:
        binned = pd.qcut(df[col], q=q, labels=False, duplicates="drop")
        out[col] = binned.astype(int)
    return out


def run_hc_bic(data: pd.DataFrame) -> set[tuple[str, str]]:
    hc = HillClimbSearch(data)
    scorer = BIC_SCORE_CLS(data)
    model = hc.estimate(scoring_method=scorer, show_progress=False)
    return set(model.edges())


def run_pc_stable(data: pd.DataFrame, alpha: float = ALPHA) -> set[tuple[str, str]]:
    pc = PC(data)
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", category=FutureWarning)
        model = pc.estimate(
            variant="stable",
            ci_test="chi_square",
            significance_level=alpha,
            show_progress=False,
        )
    return set(model.edges())


def compare_edges(name: str, edges_normal: set, edges_fault: set) -> dict:
    shared = sorted(edges_normal & edges_fault)
    added = sorted(edges_fault - edges_normal)
    removed = sorted(edges_normal - edges_fault)

    print(f"\n=== {name} ===")
    print(f"Normal edges: {len(edges_normal)} | Fault 4 edges: {len(edges_fault)}")
    print(
        f"Shared: {len(shared)} | Added in Fault 4: {len(added)} | "
        f"Removed in Fault 4: {len(removed)}"
    )
    if added:
        print("Added (Fault 4):", added)
    if removed:
        print("Removed (Normal only):", removed)

    return {
        "normal_count": len(edges_normal),
        "fault4_count": len(edges_fault),
        "shared": shared,
        "added_in_fault4": added,
        "removed_in_fault4": removed,
    }


def main():
    df = pd.read_csv(FILE_PATH, sep=";", index_col=0)
    df["STATUS"] = pd.to_numeric(df["STATUS"], errors="coerce")

    normal_raw = load_subset(df, status_val=0, n=N_SAMPLES)
    fault4_raw = load_subset(df, status_val=4, n=N_SAMPLES)

    print("Normal raw shape:", normal_raw.shape)
    print("Fault 4 raw shape:", fault4_raw.shape)

    normal_disc = discretize_quantile(normal_raw, q=3)
    fault4_disc = discretize_quantile(fault4_raw, q=3)

    normal_disc.to_csv("tep_normal_5000_disc.csv", index=False)
    fault4_disc.to_csv("tep_fault4_5000_disc.csv", index=False)

    # Correlation diff (প্রাথমিক sanity check)
    corr_diff = (fault4_raw.corr() - normal_raw.corr()).abs()
    top_pairs = (
        corr_diff.where(np.triu(np.ones(corr_diff.shape), k=1).astype(bool))
        .stack()
        .sort_values(ascending=False)
        .head(10)
    )
    print("\nTop 10 changed sensor pairs (|corr_fault4 - corr_normal|):")
    print(top_pairs)

    # Causal discovery রান
    hc_normal = run_hc_bic(normal_disc)
    hc_fault4 = run_hc_bic(fault4_disc)
    hc_summary = compare_edges("HC-BIC", hc_normal, hc_fault4)

    pc_normal = run_pc_stable(normal_disc, alpha=ALPHA)
    pc_fault4 = run_pc_stable(fault4_disc, alpha=ALPHA)
    pc_summary = compare_edges(f"PC-Stable (chi_square, alpha={ALPHA})", pc_normal, pc_fault4)

    # দুই অ্যালগরিদমের skeleton overlap (একই মোডে)
    hc_skel_norm = {tuple(sorted(e)) for e in hc_normal}
    pc_skel_norm = {tuple(sorted(e)) for e in pc_normal}
    skel_overlap = sorted(hc_skel_norm & pc_skel_norm)
    print(f"\nNormal skeleton overlap (HC vs PC): {len(skel_overlap)} edges")

    report = {
        "samples_per_mode": N_SAMPLES,
        "sensors": SENSORS,
        "alpha": ALPHA,
        "hc_bic": hc_summary,
        "pc_stable": pc_summary,
        "normal_skeleton_overlap_hc_pc": skel_overlap,
    }
    with open("tep_pilot_diff_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("\nSaved: tep_normal_5000_disc.csv, tep_fault4_5000_disc.csv, tep_pilot_diff_report.json")


if __name__ == "__main__":
    main()