import json
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.lines import Line2D

REPORT_PATH = "tep_pilot_diff_report.json"

with open(REPORT_PATH, "r", encoding="utf-8") as f:
    report = json.load(f)

sensors = report["sensors"]


def draw_diff_graph(ax, section: dict, title: str, pos: dict):
    G = nx.DiGraph()
    G.add_nodes_from(sensors)

    shared = [tuple(e) for e in section["shared"]]
    added = [tuple(e) for e in section["added_in_fault4"]]
    removed = [tuple(e) for e in section["removed_in_fault4"]]

    # নোড আঁকা
    nx.draw_networkx_nodes(
        G, pos, ax=ax,
        node_size=1900,
        node_color="#E8F0FE",
        edgecolors="#1A73E8",
        linewidths=1.8,
    )
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=8, font_weight="bold")

    # Shared (ধূসর)
    nx.draw_networkx_edges(
        G, pos, ax=ax, edgelist=shared,
        edge_color="#6C757D", width=1.8,
        arrows=True, arrowsize=14, connectionstyle="arc3,rad=0.06",
    )
    # Added in Fault 4 (সবুজ)
    nx.draw_networkx_edges(
        G, pos, ax=ax, edgelist=added,
        edge_color="#1E8E3E", width=2.4,
        arrows=True, arrowsize=15, connectionstyle="arc3,rad=0.12",
    )
    # Removed in Fault 4 (লাল ড্যাশ)
    nx.draw_networkx_edges(
        G, pos, ax=ax, edgelist=removed,
        edge_color="#D93025", width=1.8, style="dashed",
        arrows=True, arrowsize=13, connectionstyle="arc3,rad=-0.10",
        alpha=0.85,
    )

    ax.set_title(
        f"{title}\nNormal: {section['normal_count']} | Fault 4: {section['fault4_count']} "
        f"(Shared: {len(shared)}, +{len(added)}, -{len(removed)})",
        fontsize=11,
        fontweight="bold",
        pad=10,
    )
    ax.axis("off")


# দুটি গ্রাফে একই layout রাখার জন্য circular layout
temp_g = nx.Graph()
temp_g.add_nodes_from(sensors)
pos = nx.circular_layout(temp_g)

fig, axes = plt.subplots(1, 2, figsize=(16, 7.5))
draw_diff_graph(axes[0], report["hc_bic"], "HC-BIC (Normal vs Fault 4)", pos)
draw_diff_graph(axes[1], report["pc_stable"], "PC-Stable (Normal vs Fault 4)", pos)

legend_items = [
    Line2D([0], [0], color="#6C757D", lw=2, label="Shared (both modes)"),
    Line2D([0], [0], color="#1E8E3E", lw=2.5, label="Added in Fault 4"),
    Line2D([0], [0], color="#D93025", lw=2, ls="--", label="Removed in Fault 4"),
]
fig.legend(handles=legend_items, loc="lower center", ncol=3, frameon=False, fontsize=11)
plt.tight_layout(rect=[0, 0.05, 1, 1])
plt.savefig("tep_diff_graphs.png", dpi=200, bbox_inches="tight")
plt.close()

# === Summary Bar Chart ===
algos = ["HC-BIC", "PC-Stable"]
normal_counts = [report["hc_bic"]["normal_count"], report["pc_stable"]["normal_count"]]
fault4_counts = [report["hc_bic"]["fault4_count"], report["pc_stable"]["fault4_count"]]
shared_counts = [len(report["hc_bic"]["shared"]), len(report["pc_stable"]["shared"])]
added_counts = [len(report["hc_bic"]["added_in_fault4"]), len(report["pc_stable"]["added_in_fault4"])]
removed_counts = [len(report["hc_bic"]["removed_in_fault4"]), len(report["pc_stable"]["removed_in_fault4"])]

x = [0, 1]
w = 0.25

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

ax1.bar([i - w/2 for i in x], normal_counts, width=w, label="Normal", color="#1A73E8")
ax1.bar([i + w/2 for i in x], fault4_counts, width=w, label="Fault 4", color="#E37400")
ax1.set_xticks(x)
ax1.set_xticklabels(algos, fontsize=11)
ax1.set_ylabel("Number of Edges")
ax1.set_title("Total Edge Count: Normal vs Fault 4", fontweight="bold")
ax1.legend()
ax1.grid(axis="y", alpha=0.25)

ax2.bar([i - w for i in x], shared_counts, width=w, label="Shared", color="#6C757D")
ax2.bar(x, added_counts, width=w, label="Added", color="#1E8E3E")
ax2.bar([i + w for i in x], removed_counts, width=w, label="Removed", color="#D93025")
ax2.set_xticks(x)
ax2.set_xticklabels(algos, fontsize=11)
ax2.set_ylabel("Number of Edges")
ax2.set_title("Edge Shift Breakdown (Fault 4 vs Normal)", fontweight="bold")
ax2.legend()
ax2.grid(axis="y", alpha=0.25)

plt.tight_layout()
plt.savefig("tep_diff_summary_bar.png", dpi=200, bbox_inches="tight")
plt.close()

print("Saved: tep_diff_graphs.png and tep_diff_summary_bar.png")