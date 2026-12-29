#!/usr/bin/env python3
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated", "new_figures")
os.makedirs(OUT, exist_ok=True)
os.makedirs(OUT, exist_ok=True)

NAVY = "#1B365D"
SLATE = "#2C4A6E"
TEAL = "#0D7A8A"
BLUE = "#2563EB"
AMBER = "#D97706"
CRIMSON = "#B91C1C"
GREEN = "#15803D"
PURPLE = "#6D28D9"
GRAY = "#64748B"
LIGHT = "#EEF3F8"
BORDER = "#CBD5E1"
INK = "#1E293B"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": BORDER,
    "axes.linewidth": 0.8,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": "#475569",
    "ytick.color": "#475569",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

def style_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

def fig_corpus():
    items = [
        ("Agentic AI & LLM Architectures", 252, "Technical"),
        ("Advanced Quantum Physics", 171, "Technical"),
        ("Biological & Neural Computing", 105, "Technical"),
        ("Sovereign AI & Compute Equity", 101, "Policy & Sovereignty"),
        ("Quantum Computing & Dual-Clock Readiness", 97, "Technical"),
        ("Liquid Statecraft & Fluid Institutionalism", 83, "Policy & Sovereignty"),
        ("Trade & Economic Diplomacy", 64, "Policy & Sovereignty"),
        ("Cognitive Sovereignty & LLM Critique", 63, "Policy & Sovereignty"),
        ("WSIS & UN Digital Governance", 56, "Policy & Sovereignty"),
        ("Macroeconomics & Blockchain Political Economy", 43, "Policy & Sovereignty"),
        ("Palimpsestic Cybersecurity & Post-IP Gatekeeping", 23, "Policy & Sovereignty"),
        ("Energy Security & Geopolitics", 13, "Policy & Sovereignty"),
        ("Sovereign AI in Jute & Natural Fibre", 7, "Sectoral"),
        ("AI-Native 6G Telecommunications", 7, "Sectoral"),
        ("Real Estate & Housing (REHAB, Dec 2026)", 4, "Sectoral"),
        ("Other 8 Corpus Themes (combined)", 306, "Other"),
    ]
    named = sorted(items[:-1], key=lambda x: x[1], reverse=True)
    ordered = (named + [items[-1]])[::-1]
    colors_map = {"Technical": NAVY, "Policy & Sovereignty": TEAL, "Sectoral": AMBER, "Other": "#94A3B8"}

    fig, ax = plt.subplots(figsize=(9.5, 6.2), dpi=300)
    labels = [x[0] for x in ordered]
    vals = [x[1] for x in ordered]
    cols = [colors_map[x[2]] for x in ordered]
    y = np.arange(len(ordered))
    bars = ax.barh(y, vals, color=cols, height=0.68, edgecolor="none")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.8)
    ax.set_xlim(0, 360)
    ax.set_xlabel("Catalogued Works (Thematic Publication List, 24 December 2026)", fontsize=9, fontweight="bold", labelpad=6)
    ax.grid(axis="x", linestyle="--", alpha=0.4, color=BORDER)
    ax.set_axisbelow(True)
    style_ax(ax)

    for bar, v in zip(bars, vals):
        pct = v / 1395 * 100
        ax.text(v + 4, bar.get_y() + bar.get_height()/2, f"{v} ({pct:.1f}%)",
                va="center", ha="left", fontsize=8.2, fontweight="bold", color=INK)

    legend_handles = [
        mpatches.Patch(color=NAVY, label="Technical Foundations (625 works, 44.8%)"),
        mpatches.Patch(color=TEAL, label="Policy, Diplomacy & Sovereignty (446 works, 32.0%)"),
        mpatches.Patch(color=AMBER, label="Sectoral Deployments (18 works, 1.3%)"),
        mpatches.Patch(color="#94A3B8", label="Other 8 Themes (306 works, 21.9%)"),
    ]
    ax.legend(handles=legend_handles, loc="lower right", frameon=True, facecolor="white", edgecolor=BORDER, fontsize=8)
    ax.set_title("KSCCN Thematic Corpus Architecture (1,395 Catalogued Works, 23 Themes)",
                 fontsize=11.5, fontweight="bold", color=NAVY, pad=12, loc="left")
    fig.text(0.01, 0.01, "Source: KSCCN Thematic Publication List (24 December 2026), Section 1. Counts reflect listed corpus works.",
             fontsize=7.5, color=GRAY, style="italic")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(os.path.join(OUT, "fig02_corpus_architecture.png"), dpi=300)
    plt.close(fig)

def fig_timeline():
    rows = [
        ("T1: Bankable Compute & Ownership Finance", 2027, 2032, NAVY),
        ("T2: Sovereign Edge & Capable Tiny Models", 2027, 2030, NAVY),
        ("T3: Energy as Binding Compute Constraint", 2027, 2035, TEAL),
        ("T4: Quantum Simulation Before CRQC", 2027, 2033, BLUE),
        ("T5: Post-Quantum Diversity & Crypto-Agility", 2027, 2031, BLUE),
        ("T6: Agent Memory & Post-IP Battlespace", 2027, 2032, BLUE),
        ("T7: Cognitive & Semantic Sovereignty", 2027, 2035, AMBER),
        ("T8: Governed Digital Heritage & Vaults", 2027, 2035, AMBER),
        ("T9: Trade Shift to Verified Proof & Skills", 2027, 2032, GREEN),
        ("T10: Verifiable AI Floors & Tested Exits", 2027, 2030, GREEN),
        ("Frontier A: Bio, Organoid & Neuromorphic", 2027, 2038, PURPLE),
        ("Frontier B: City-Level Cryptographic Stack", 2027, 2035, PURPLE),
        ("Frontier C: Post-PQ Physical Archival Forks", 2032, 2040, PURPLE),
    ][::-1]

    fig, ax = plt.subplots(figsize=(9.8, 6.2), dpi=300)
    y = np.arange(len(rows))
    for idx, (label, s, e, col) in enumerate(rows):
        is_frontier = label.startswith("Frontier")
        ax.barh(idx, e - s, left=s, height=0.62, color=col, alpha=0.88 if not is_frontier else 0.72,
                edgecolor=col if is_frontier else "none", hatch="//" if is_frontier else None)
        ax.text(e + 0.15, idx, f"{s}–{e}", va="center", ha="left", fontsize=8, fontweight="bold", color=col)

    ax.axhline(2.5, color=NAVY, linestyle=":", linewidth=1.1, alpha=0.7)
    ax.text(2041.5, 2.65, "Core 10 Mega Trends (2027–2035) ↑", ha="right", va="bottom", fontsize=7.8, color=NAVY, fontweight="bold")
    ax.text(2041.5, 2.35, "Horizon-Expanding Frontiers (2027–2040) ↓", ha="right", va="top", fontsize=7.8, color=PURPLE, fontweight="bold")

    for mx in [2027.05, 2029.85, 2030.6]:
        ax.axvline(mx, color=CRIMSON, linestyle="--", linewidth=0.9, alpha=0.65)

    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in rows], fontsize=8.4)
    ax.set_xlim(2026.5, 2042.0)
    ax.set_xticks(range(2027, 2041))
    ax.set_xticklabels([str(yr) for yr in range(2027, 2041)], fontsize=8.2)
    ax.set_xlabel("Forecast Horizon (Years)", fontsize=9, fontweight="bold", labelpad=6)
    ax.grid(axis="x", linestyle="--", alpha=0.35, color=BORDER)
    ax.set_axisbelow(True)
    style_ax(ax)

    ax.text(2027.1, 13.05, "Jan 2027: EU Data Act", fontsize=7.4, color=CRIMSON, ha="left", fontweight="bold")
    ax.text(2029.85, 13.05, "Nov 2029: LDC Grad.", fontsize=7.4, color=CRIMSON, ha="center", fontweight="bold")
    ax.text(2030.7, 12.6, "2030: EU CSW-CERTEX", fontsize=7.4, color=CRIMSON, ha="left", fontweight="bold")

    ax.set_ylim(-0.7, 13.6)
    ax.set_title("KSCCN Foresight Horizon: Ten Core Mega Trends (2027–2035) and Three Frontiers (2027–2040)",
                 fontsize=11, fontweight="bold", color=NAVY, pad=10, loc="left")
    fig.text(0.01, 0.01, "Source: Table 1 & Sections 2–7. Dashed vertical lines mark statutory and trade compliance milestones cited in text.",
             fontsize=7.5, color=GRAY, style="italic")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(os.path.join(OUT, "fig03_horizon_timeline.png"), dpi=300)
    plt.close(fig)

def fig_edge_market():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 4.3), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]})

    cats = ["Edge AI Hardware\n(Mordor Intelligence)", "Edge AI Processors\n(Yole Group)"]
    x = np.arange(len(cats))
    w = 0.34
    base_vals = [30.74, 86.8]
    proj_vals = [68.73, 173.4]
    b1 = ax1.bar(x - w/2, base_vals, width=w, color=SLATE, label="Baseline (2026 / 2025)")
    b2 = ax1.bar(x + w/2, proj_vals, width=w, color=TEAL, label="2031 Forecast")

    for bar, lbl in zip(b1, ["$30.74B\n(2026)", "$86.8B\n(2025)"]):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3.5, lbl,
                 ha="center", va="bottom", fontsize=8, fontweight="bold", color=SLATE)
    for bar, lbl in zip(b2, ["$68.73B\n(+124%)", "$173.4B\n(+100%)"]):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3.5, lbl,
                 ha="center", va="bottom", fontsize=8, fontweight="bold", color=TEAL)

    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, fontsize=8.5, fontweight="bold")
    ax1.set_ylabel("Market Value (USD Billions)", fontsize=8.8, fontweight="bold")
    ax1.set_ylim(0, 215)
    ax1.grid(axis="y", linestyle="--", alpha=0.4, color=BORDER)
    ax1.set_axisbelow(True)
    ax1.legend(loc="upper left", fontsize=8, frameon=True, facecolor="white", edgecolor=BORDER)
    ax1.set_title("A. Projected Edge AI Market Expansion", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=8)
    style_ax(ax1)

    chokepoints = [
        "Arm Mobile Processor\nCore Licensing",
        "TSMC Global Edge AI\nChip Manufacturing",
        "Top 5 Hardware Vendors\n(NVIDIA, Qualcomm, Intel,\nApple, Samsung; 2025)",
    ][::-1]
    shares = [57.5, 60.0, 90.0]
    share_labels = ["55%–60%", ">60%", ">90%"]
    cols_b = [AMBER, BLUE, CRIMSON]
    y2 = np.arange(len(chokepoints))
    bars2 = ax2.barh(y2, shares, height=0.52, color=cols_b, alpha=0.88)
    ax2.errorbar(57.5, 0, xerr=2.5, fmt="none", ecolor=INK, elinewidth=1.4, capsize=4)

    for bar, lbl in zip(bars2, share_labels):
        ax2.text(bar.get_width() + 3.0, bar.get_y() + bar.get_height()/2, lbl,
                 va="center", ha="left", fontsize=8.5, fontweight="bold", color=INK)

    ax2.set_yticks(y2)
    ax2.set_yticklabels(chokepoints, fontsize=8.2)
    ax2.set_xlim(0, 115)
    ax2.set_xlabel("Global Market / Supply Share (%)", fontsize=8.8, fontweight="bold")
    ax2.grid(axis="x", linestyle="--", alpha=0.4, color=BORDER)
    ax2.set_axisbelow(True)
    ax2.set_title("B. Upstream Silicon Concentration Chokepoints", fontsize=9.8, fontweight="bold", color=NAVY, loc="left", pad=8)
    style_ax(ax2)

    fig.suptitle("Sovereign Edge Economics: Rapid Hardware Expansion Amid Concentrated Upstream Silicon",
                 fontsize=11, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    fig.text(0.01, 0.01, "Sources: Mordor Intelligence (2026) and Yole Group (2025/2026), as cited in Section 2 (Mega Trend 2).",
             fontsize=7.5, color=GRAY, style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    fig.savefig(os.path.join(OUT, "fig05_edge_ai_market.png"), dpi=300)
    plt.close(fig)

def fig_pqc_matrix():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 4.7), dpi=300, gridspec_kw={"width_ratios": [1.38, 1.0]})

    schemes = [
        ("ML-KEM (FIPS 203)", "Structured Lattice", "Finalised Aug 2024", "Primary Hybrid KEM", GREEN),
        ("ML-DSA (FIPS 204)", "Structured Lattice", "Finalised Aug 2024", "Enterprise Signing", GREEN),
        ("SLH-DSA (FIPS 205)", "Stateless Hash", "Finalised Aug 2024", "Orthogonal Root CA", TEAL),
        ("HQC (plan FIPS 207)", "Code (Quasi-Cyclic)", "Selected Mar 2025", "Agile Backup KEM", BLUE),
        ("FrodoKEM (ISO 18033-2)", "Unstructured LWE", "ISO Amd 2:2026", "15–30 yr Backup", BLUE),
        ("FN-DSA (draft FIPS 206)", "Structured NTRU", "Draft Pending", "Freeze Until Final", AMBER),
        ("McEliece / HAWK", "Goppa / Mod-LIP", "Advised / Withdrawn", "Exclude (Attrition)", CRIMSON),
    ][::-1]

    ax1.axis("off")
    ax1.set_xlim(0, 10)
    ax1.set_ylim(-0.5, len(schemes) + 0.7)
    ax1.set_title("A. PPQC Algorithmic Diversity & Deployment Posture (Dec 2026)", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=6)

    ax1.text(0.1, len(schemes) + 0.15, "Scheme", fontsize=8, fontweight="bold", color=NAVY)
    ax1.text(3.45, len(schemes) + 0.15, "Hardness Family", fontsize=8, fontweight="bold", color=NAVY)
    ax1.text(6.45, len(schemes) + 0.15, "PPQC Layering Role", fontsize=8, fontweight="bold", color=NAVY)
    ax1.plot([0, 9.9], [len(schemes) - 0.05, len(schemes) - 0.05], color=NAVY, lw=1.0)

    for idx, (name, fam, stat, role, col) in enumerate(schemes):
        bg = LIGHT if idx % 2 == 0 else "white"
        rect = FancyBboxPatch((0.0, idx - 0.36), 9.9, 0.72, boxstyle="round,pad=0.02", facecolor=bg, edgecolor="none")
        ax1.add_patch(rect)
        ax1.text(0.1, idx + 0.10, name, fontsize=7.8, fontweight="bold", color=INK, va="center")
        ax1.text(0.1, idx - 0.17, stat, fontsize=6.8, color=GRAY, va="center")
        ax1.text(3.45, idx, fam, fontsize=7.7, color=INK, va="center")
        pill = FancyBboxPatch((6.35, idx - 0.24), 3.45, 0.48, boxstyle="round,pad=0.04", facecolor=col, edgecolor="none", alpha=0.9)
        ax1.add_patch(pill)
        ax1.text(8.08, idx, role, fontsize=7.3, fontweight="bold", color="white", va="center", ha="center")

    size_labels = [
        "ECDSA-256\n(Classical ref.)",
        "ML-KEM\n(FIPS 203 keys)",
        "ML-DSA\n(FIPS 204 sigs)",
        "SLH-DSA\n(FIPS 205 sigs)",
    ]
    mins = [64, 800, 2420, 7900]
    maxs = [64, 1568, 4627, 49900]
    cols_s = [GRAY, GREEN, BLUE, TEAL]
    y_s = np.arange(len(size_labels))

    for idx, (mn, mx, col) in enumerate(zip(mins, maxs, cols_s)):
        if mn == mx:
            ax2.plot(mn, idx, "o", color=col, markersize=8)
            ax2.text(mn * 1.4, idx, "~64 B", va="center", fontsize=8, fontweight="bold", color=GRAY)
        else:
            ax2.hlines(idx, mn, mx, color=col, linewidth=7, alpha=0.85)
            ax2.plot([mn, mx], [idx, idx], "o", color=col, markersize=6)
            lbl = f"{mn:,}–{mx:,} B" if mx < 10000 else f"{mn/1000:.1f}–{mx/1000:.1f} KB"
            ax2.text(mx * 1.3, idx, lbl, va="center", fontsize=7.7, fontweight="bold", color=col)

    ax2.set_xscale("log")
    ax2.set_xlim(30, 500000)
    ax2.set_yticks(y_s)
    ax2.set_yticklabels(size_labels, fontsize=8.1)
    ax2.set_xlabel("Artifact Size (Bytes, Log Scale)", fontsize=8.5, fontweight="bold")
    ax2.grid(axis="x", which="both", linestyle="--", alpha=0.35, color=BORDER)
    ax2.set_axisbelow(True)
    ax2.set_title("B. PQC Artifact Footprint vs. ECDSA", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=6)
    style_ax(ax2)

    fig.suptitle("Post-Quantum Cryptographic Diversity, Layering Posture, and Bandwidth Trade-Offs (December 2026)",
                 fontsize=10.8, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    fig.text(0.01, 0.01, "Source: Table 2 (NIST FIPS 203/204/205, HQC selection Mar 2025, ISO/IEC 18033-2 Amd 2:2026, BSI Sep 2026). ECDSA ~64 B shown per Table 2 (~50x smaller than ML-DSA-65).",
             fontsize=7.3, color=GRAY, style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    fig.savefig(os.path.join(OUT, "fig07_pqc_diversity.png"), dpi=300)
    plt.close(fig)

def fig_heritage_breaks():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 4.4), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.25]})

    stages = ["Pre-Unlearning\nSTEM Baseline", "After Approximate\nUnlearning", "After 2-Epoch\nFine-Tuning (RTT)"]
    accs = [55, 33, 46]
    cols = [NAVY, TEAL, CRIMSON]
    bars = ax1.bar(stages, accs, width=0.52, color=cols, alpha=0.9)
    for bar, v in zip(bars, accs):
        ax1.text(bar.get_x() + bar.get_width()/2, v + 1.5, f"{v}%",
                 ha="center", va="bottom", fontsize=9, fontweight="bold", color=INK)
    ax1.annotate("Recovers >50% of\nunlearned drop\n(+13 pp of −22 pp)",
                 xy=(2, 46), xytext=(1.0, 58),
                 arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.2),
                 fontsize=7.8, fontweight="bold", color=CRIMSON, ha="center",
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="#FEF2F2", edgecolor=CRIMSON, lw=0.8))

    ax1.set_ylim(0, 70)
    ax1.set_ylabel("STEM Benchmark Accuracy (%)", fontsize=8.8, fontweight="bold")
    ax1.grid(axis="y", linestyle="--", alpha=0.4, color=BORDER)
    ax1.set_axisbelow(True)
    ax1.set_title("A. Technical Remedy Limits: Unlearning Reversal", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=8)
    style_ax(ax1)

    fund_labels = [
        "CBD Cali Fund Actual\n(Oct 2026)",
        "UN AI Fund Hard Cash\n(Oct 2026)",
        "CBD Cali Fund Target\n(Lower Bound / yr)",
        "UN SG AI Fund Target\n(A/80/817)",
        "CBD Cali Fund Target\n(Upper Bound / yr)",
        "KSCCN Vol. III Heritage\nBenchmark",
        "Private GPU-Backed Debt\n(Closed 2023–Dec 2026)",
    ]
    fund_vals = [8990, 1e6, 929e6, 3e9, 3.6e9, 6.9e9, 205e9]
    fund_txts = ["$8,990", "$1.0M", "$929M", "$3.0B", "$3.6B", "$6.9B", "$205B"]
    fund_cols = [CRIMSON, CRIMSON, AMBER, SLATE, AMBER, TEAL, NAVY]
    y2 = np.arange(len(fund_labels))
    bars2 = ax2.barh(y2, fund_vals, height=0.62, color=fund_cols, alpha=0.9)
    ax2.set_xscale("log")
    ax2.set_xlim(1e3, 4e12)
    for bar, txt, col in zip(bars2, fund_txts, fund_cols):
        ax2.text(bar.get_width() * 1.4, bar.get_y() + bar.get_height()/2, txt,
                 va="center", ha="left", fontsize=8, fontweight="bold", color=col)

    ax2.set_yticks(y2)
    ax2.set_yticklabels(fund_labels, fontsize=7.8)
    ax2.set_xlabel("USD (Logarithmic Scale — 7+ Orders of Magnitude)", fontsize=8.4, fontweight="bold")
    ax2.grid(axis="x", which="major", linestyle="--", alpha=0.4, color=BORDER)
    ax2.set_axisbelow(True)
    ax2.set_title("B. Multilateral Benefit-Sharing & AI Capital Chasm (2026)", fontsize=9.5, fontweight="bold", color=NAVY, loc="left", pad=8)
    style_ax(ax2)

    fig.suptitle("Post-Generative Heritage Audit: Unlearning Fragility and the 2026 Multilateral Capitalisation Gap",
                 fontsize=10.8, fontweight="bold", color=NAVY, x=0.02, ha="left", y=0.98)
    fig.text(0.01, 0.01, "Sources: Table 3 & Introduction (ICML 2026 / Modulai RTT; CBD Cali Fund Oct 2026; ImpactLab Global Oct 2026; amcompute.com Dec 2026).",
             fontsize=7.3, color=GRAY, style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 0.93])
    fig.savefig(os.path.join(OUT, "fig10_heritage_breaks.png"), dpi=300)
    plt.close(fig)

def fig_eu_trade_timeline():
    events = [
        (2026.04, "CBAM Definitive Regime\n(Jan 2026; RMG & jute excluded)", GRAY, 1, 2026.15),
        (2026.55, "ESPR Unsold Apparel Ban\nLarge Firms (19 Jul 2026)", CRIMSON, -1, 2026.15),
        (2026.58, "EU Central DPP Registry Live\n(20 Jul 2026; Reg 2026/1778)", NAVY, 2, 2026.85),
        (2026.62, "PPWR Full Effect\n(12 Aug 2026)", TEAL, -2, 2026.95),
        (2026.74, "ECGT Anti-Greenwashing\n(27 Sep 2026)", AMBER, 1, 2027.55),
        (2027.17, "ESPR Disclosure Format\n(2 Mar 2027)", CRIMSON, -1, 2027.80),
        (2027.85, "EU Textiles Delegated Act\n(Planned Q4 2027)", NAVY, 2, 2028.45),
        (2029.50, "Mandatory Textiles DPP\n(~Mid-2029)", NAVY, -2, 2029.20),
        (2029.88, "Bangladesh LDC Graduation\n(Deferred to Nov 2029)", PURPLE, 1, 2029.95),
        (2030.55, "ESPR Medium Firms (Jul 2030)\nCSW-CERTEX (Aug 2030)\n& PPWR 100% Recyclable", TEAL, -1, 2030.50),
    ]

    fig, ax = plt.subplots(figsize=(9.8, 4.7), dpi=300)
    ax.axhline(0, color=NAVY, lw=2.2, zorder=2)

    ax.axvspan(2027.0, 2029.9, color=LIGHT, alpha=0.85, zorder=0)
    ax.text(2028.45, 2.68, "Critical 2027–2029 Sovereign Traceability & Preparation Window",
            ha="center", va="center", fontsize=8.3, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor=NAVY, lw=0.8))

    y_levels = {1: 0.92, 2: 1.85, -1: -0.92, -2: -1.88}
    for yr, lbl, col, lvl, xt in events:
        yt = y_levels[lvl]
        ax.plot([yr, xt], [0, yt * 0.85], color=col, lw=1.0, alpha=0.85, zorder=3)
        ax.scatter([yr], [0], color=col, s=55, zorder=4, edgecolor="white", linewidth=1.0)
        va = "bottom" if yt > 0 else "top"
        ax.text(xt, yt * 0.90, lbl, ha="center", va=va, fontsize=7.1, fontweight="bold", color=col,
                bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor=col, lw=0.7, alpha=0.96))

    ax.set_xlim(2025.5, 2031.3)
    ax.set_ylim(-2.95, 3.05)
    ax.set_xticks([2026, 2027, 2028, 2029, 2030, 2031])
    ax.set_xticklabels(["2026", "2027", "2028", "2029", "2030", "2031"], fontsize=8.8, fontweight="bold")
    ax.set_yticks([])
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.set_title("EU Regulatory Compliance Activation vs. Deferred LDC Graduation (2026–2030)",
                 fontsize=11, fontweight="bold", color=NAVY, loc="left", pad=8)
    fig.text(0.01, 0.01, "Source: Table 4 & Section 6 (Mega Trend 9). Apparel and jute face immediate exposure via ESPR, DPP, PPWR, and ECGT rather than CBAM.",
             fontsize=7.3, color=GRAY, style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(os.path.join(OUT, "fig12_eu_trade_timeline.png"), dpi=300)
    plt.close(fig)

def fig_synthesis_schematic():
    fig, ax = plt.subplots(figsize=(9.8, 5.4), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    ax.text(0.1, 5.9, "Cross-Stack Feedback Loops and the Three-Phase Sovereign Operational Roadmap (2027–2035)",
            fontsize=10.8, fontweight="bold", color=NAVY)
    ax.text(0.1, 5.6, "Illustrative Architectural Schematic synthesising Section 8 compounding dynamics and Table 5 phased instruments",
            fontsize=8.1, style="italic", color=GRAY)

    ax.text(2.15, 5.2, "FOUR CROSS-STACK FEEDBACK LOOPS", ha="center", fontsize=8.6, fontweight="bold", color=NAVY)
    loops = [
        ("1. Energy–Edge–Finance Triangle", "Trends 1, 2 & 3: 62.5% fuel import exposure ->\n30.9% liquid cooling + solar PPAs + 7B LoRA edge", NAVY, 4.15),
        ("2. AI–Cryptanalysis–Agility Loop", "Trends 4, 5 & 6: AI-assisted cryptanalysis +\nagent attacks -> CBOMs, PPQC & memory gates", BLUE, 2.95),
        ("3. Semantic–Unlearning–Heritage Lock-In", "Trends 6, 7 & 8: Unlearning reversal +\ndistillation -> local tokenisers & gated Vaults", AMBER, 1.75),
        ("4. Trade Proof–Governance Exit Convergence", "Trends 9 & 10: EU DPP/PPWR & Data Act ->\nopen traceability & rehearsed provider exits", GREEN, 0.55),
    ]
    for title, desc, col, y0 in loops:
        box = FancyBboxPatch((0.15, y0), 4.05, 0.96, boxstyle="round,pad=0.06", facecolor=LIGHT, edgecolor=col, linewidth=1.4)
        ax.add_patch(box)
        ax.text(0.30, y0 + 0.68, title, fontsize=7.9, fontweight="bold", color=col)
        ax.text(0.30, y0 + 0.28, desc, fontsize=7.0, color=INK, va="center")

    ax.text(7.55, 5.2, "THREE-PHASE OPERATIONAL ROADMAP", ha="center", fontsize=8.6, fontweight="bold", color=TEAL)
    phases = [
        ("PHASE I · Immediate Procurement (2027)",
         "• 5-point KSCCN floor, Nacra logging & live exit drills\n• CycloneDX CBOMs, X25519MLKEM768 & memory gates\n• Open-standards RMG/jute DPP & PPWR pilot",
         NAVY, 3.65),
        ("PHASE II · Consolidation & Scaling (2028–2030)",
         "• BSAIF Phase 1–2 (2–10 MW, PUE <=1.20) & GSCB\n• Multi-tenant Bangla LoRA SLMs (<1.3x token ratio)\n• Gender-responsive RMG automation training (>55% share)",
         TEAL, 2.00),
        ("PHASE III · Structural Sovereignty (2031–2035)",
         "• Native PQC & compute sovereignty in AI-native 6G\n• Federated Southern Cultural Knowledge Vaults\n• 6-layer cryptographic municipal Civic Stack pilots",
         PURPLE, 0.35),
    ]
    for title, desc, col, y0 in phases:
        box = FancyBboxPatch((5.35, y0), 4.45, 1.38, boxstyle="round,pad=0.06", facecolor="white", edgecolor=col, linewidth=1.5)
        ax.add_patch(box)
        hdr = FancyBboxPatch((5.35, y0 + 1.04), 4.45, 0.34, boxstyle="round,pad=0.04", facecolor=col, edgecolor="none")
        ax.add_patch(hdr)
        ax.text(5.50, y0 + 1.21, title, fontsize=7.9, fontweight="bold", color="white", va="center")
        ax.text(5.50, y0 + 0.52, desc, fontsize=7.0, color=INK, va="center", linespacing=1.35)

    arrow_pairs = [
        ((4.25, 4.6), (5.30, 2.75), NAVY),
        ((4.25, 3.4), (5.30, 4.35), BLUE),
        ((4.25, 2.2), (5.30, 2.60), AMBER),
        ((4.25, 2.0), (5.30, 1.05), AMBER),
        ((4.25, 1.0), (5.30, 4.15), GREEN),
        ((4.25, 0.9), (5.30, 2.45), GREEN),
    ]
    for (x0, y0), (x1, y1), col in arrow_pairs:
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.2, alpha=0.75, connectionstyle="arc3,rad=0.06"))

    ax.annotate("", xy=(7.55, 3.46), xytext=(7.55, 3.62), arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.6))
    ax.annotate("", xy=(7.55, 1.81), xytext=(7.55, 1.97), arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.6))

    fig.text(0.01, 0.01, "Illustrative schematic derived from Section 8 (Compounding Dynamics) and Table 5 (Sequenced Operational Action Agenda, 2027–2035).",
             fontsize=7.3, color=GRAY, style="italic")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(os.path.join(OUT, "fig13_synthesis_roadmap.png"), dpi=300)
    plt.close(fig)

if __name__ == "__main__":
    fig_corpus()
    fig_timeline()
    fig_edge_market()
    fig_pqc_matrix()
    fig_heritage_breaks()
    fig_eu_trade_timeline()
    fig_synthesis_schematic()
    print("Generated all 7 new figures cleanly.")
