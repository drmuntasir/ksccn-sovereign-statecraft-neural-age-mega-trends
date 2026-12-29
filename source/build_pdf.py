#!/usr/bin/env python3
"""KSCCN house-style PDF generator for:
Mamun, 'Sovereign Statecraft in the Neural Age: A Comprehensive KSCCN Mega Trends Paper (2027-2035)'
Usage:
    python3 build_pdf.py [DOI]
Default DOI: 10.5281/zenodo.25755330
"""
import os
import re
import sys
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import Color, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    Table, TableStyle, HRFlowable, Image, KeepTogether
)

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "source_text", "paper_source.md")
ORIG_DIR = os.path.join(BASE, "figures")
NEW_DIR = os.path.join(BASE, "figures")
OUT_DIR = os.path.join(BASE, "source", "generated")
os.makedirs(OUT_DIR, exist_ok=True)
OUT = os.path.join(OUT_DIR, "KSCCN_Sovereign_Statecraft_in_the_Neural_Age.pdf")

DOI = sys.argv[1].strip() if len(sys.argv) > 1 else "10.5281/zenodo.25755330"

pdfmetrics.registerFont(TTFont("DejaVuSerif", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("DejaVuSerif-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"))

TITLE = "Sovereign Statecraft in the Neural Age: A Comprehensive KSCCN Mega Trends Paper (2027\u20132035)"
SUBTITLE = "Managed interdependence, late-2026 empirical benchmarks, and a three-phase operational agenda across ten mega trends and three frontiers"
RUNNING = "Sovereign Statecraft in the Neural Age (2027\u20132035)"
KICKER = "KSCCN SERIES&nbsp;&nbsp;\u00b7&nbsp;&nbsp;TECHNOLOGY FORESIGHT AND SOVEREIGN STATECRAFT"
DATE = "29 December 2026"
AUTHOR = "Dr Syed Muntasir Mamun"
ORCID = "0000-0001-6845-2853"
COMPANION = "Companion expanded mega-trends paper to Ten Mega Predictions for Technology (DOI: 10.5281/zenodo.25754688). KSCCN."

NAVY = Color(.105882, .211765, .364706)     # #1B365D
INK = Color(.141176, .188235, .266667)      # #243044
MUTED = Color(.239216, .309804, .4)         # #3D4F66
SUBH = Color(.172549, .290196, .431373)     # #2C4A6E
PALE = Color(.541176, .627451, .721569)     # #8AA0B8
ROWALT = Color(.933333, .952941, .972549)   # #EEF3F8
WMARK = Color(.72, .76, .82)

LM = RM = 18 * mm
TM = BM = 20 * mm
PW, PH = A4
FRAME_W = PW - LM - RM - 12

S = {
    "kicker": ParagraphStyle("kicker", fontName="Times-Bold", fontSize=9, leading=12, alignment=TA_CENTER, textColor=NAVY, spaceAfter=6),
    "title": ParagraphStyle("title", fontName="Times-Bold", fontSize=14.5, leading=18.5, alignment=TA_CENTER, textColor=NAVY, spaceAfter=5),
    "subtitle": ParagraphStyle("subtitle", fontName="Times-Italic", fontSize=10.5, leading=13.5, alignment=TA_CENTER, textColor=INK, spaceAfter=0),
    "author": ParagraphStyle("author", fontName="Times-Roman", fontSize=11, leading=14, alignment=TA_CENTER, textColor=INK, spaceAfter=1),
    "meta": ParagraphStyle("meta", fontName="Times-Italic", fontSize=9, leading=12, alignment=TA_CENTER, textColor=MUTED, spaceAfter=2),
    "h1": ParagraphStyle("h1", fontName="Times-Bold", fontSize=12, leading=15.4, textColor=NAVY, spaceBefore=12, spaceAfter=4, keepWithNext=1),
    "h2": ParagraphStyle("h2", fontName="Times-Bold", fontSize=10.6, leading=13.8, textColor=SUBH, spaceBefore=9, spaceAfter=3, keepWithNext=1),
    "body": ParagraphStyle("body", fontName="Times-Roman", fontSize=10, leading=13.2, alignment=TA_JUSTIFY, textColor=INK, spaceAfter=6.2),
    "ref": ParagraphStyle("ref", fontName="Times-Roman", fontSize=8.7, leading=11.4, alignment=TA_LEFT, textColor=INK, leftIndent=14, firstLineIndent=-14, spaceAfter=3.2),
    "cell": ParagraphStyle("cell", fontName="Times-Roman", fontSize=7.4, leading=9.6, textColor=INK),
    "cellb": ParagraphStyle("cellb", fontName="Times-Bold", fontSize=7.4, leading=9.6, textColor=INK),
    "cellh": ParagraphStyle("cellh", fontName="Times-Bold", fontSize=7.5, leading=9.8, textColor=white),
    "caption": ParagraphStyle("caption", fontName="Times-Italic", fontSize=8.5, leading=11.2, textColor=MUTED, spaceBefore=4, spaceAfter=9, alignment=TA_LEFT),
    "figcap": ParagraphStyle("figcap", fontName="Times-Italic", fontSize=8.5, leading=11.2, textColor=MUTED, spaceBefore=4, spaceAfter=10, alignment=TA_CENTER),
    "endnote": ParagraphStyle("endnote", fontName="Times-Italic", fontSize=8.5, leading=11, alignment=TA_LEFT, textColor=MUTED),
}

ABSTRACT = [
    "This expanded KSCCN mega-trends working paper synthesises the 1,395-work KSCCN thematic corpus (as of 24 December 2026) alongside late-2026 empirical, financial, cryptographic, and regulatory benchmarks to establish ten interlocking mega trends (2027\u20132035) and three horizon-expanding frontiers (2027\u20132040) for sovereign statecraft across the Global South. Written as a companion to <i>Ten Mega Predictions for Technology</i> (Mamun, 2026, DOI: 10.5281/zenodo.25754688), the paper operationalises <i>managed interdependence</i>\u2014a posture rejecting both autarky and perpetual foreign-currency rental in favour of verifiable local control, capital-light edge architectures, assumption-independent cryptographic agility, governed cultural heritage infrastructure, and rehearsed institutional exits.",
    "Across five interlocking strata governed by the KSCCN Triple-Lock criterion, the paper documents a 205,000-to-1 financing asymmetry between private GPU-backed credit (USD 205 billion) and hard multilateral AI pledges (USD 1 million), quantifies warm-water liquid-cooling savings (30.9% gross power reduction) under fuel-import volatility, reconciles dual-clock quantum simulation and post-quantum diversity, audits agent-memory and post-IP perimeter failures, measures the Bangla tokenisation tax (5.91\u00d7 cut to 1.18\u00d7), evaluates structural breaks in cultural heritage protection, and maps EU digital trade mandates against manufacturing automation risks. Thirteen numbered figures and five structured tables anchor each trend to falsifiable signposts and a three-phase 2027\u20132035 operational agenda."
]

FIGURES = {
    1: (os.path.join(NEW_DIR, "fig01_corpus_architecture.png"),
        "Figure 1. KSCCN Thematic Corpus Architecture across 1,395 catalogued works and 23 themes (24 December 2026), grouped by technical foundations, policy and sovereignty inquiries, and sectoral deployments.",
        320),
    2: (os.path.join(ORIG_DIR, "fig02_sovereign_technology_stack.png"),
        "Figure 2. The KSCCN Sovereign Technology Stack Across Five Interlocking Strata: Managed Interdependence (2027\u20132035) stabilised by the Triple-Lock (Material, Civic, and Public Triads). Interactive source archived in interactive_graphics.zip (graphics/01.html).",
        560),
    3: (os.path.join(NEW_DIR, "fig03_horizon_timeline.png"),
        "Figure 3. KSCCN Foresight Horizon (2027\u20132040): Ten core mega trends (2027\u20132035) and three horizon-expanding frontiers (2027\u20132040), overlaid with statutory and trade compliance milestones cited in text.",
        330),
    4: (os.path.join(ORIG_DIR, "fig04_gpu_credit_and_rates.png"),
        "Figure 4. Private GPU Credit Surges Past USD 205 Billion While Multilateral AI Funding Stalls Near Zero: top five closed GPU-backed private financings and IndiaAI pooled procurement rates versus global medians. Interactive source in interactive_graphics.zip (graphics/02.html).",
        560),
    5: (os.path.join(NEW_DIR, "fig05_edge_ai_market.png"),
        "Figure 5. Sovereign Edge Economics: projected Edge AI hardware and processor market expansion (2025\u20132031) alongside upstream silicon concentration chokepoints (Mordor Intelligence, 2026; Yole Group, 2025/2026).",
        250),
    6: (os.path.join(ORIG_DIR, "fig06_liquid_cooling.png"),
        "Figure 6. Warm-Water Liquid Cooling Cuts Sovereign AI Factory Power by 30.9% and Shields Against Hormuz LNG Shocks: 10 MW IT steady-state gross electrical demand and marginal annual LNG fuel cost sensitivity. Interactive source in interactive_graphics.zip (graphics/03.html).",
        540),
    7: (os.path.join(NEW_DIR, "fig07_pqc_diversity.png"),
        "Figure 7. Post-Quantum Cryptographic Diversity, PPQC Layering Posture, and Artifact Bandwidth Trade-Offs (December 2026), visualising the seven schemes audited in Table 2.",
        265),
    8: (os.path.join(ORIG_DIR, "fig08_agent_reliability_and_security.png"),
        "Figure 8. Autonomous Agents Decay Rapidly Over Multi-Step Chains While Legacy Network Perimeters Fail: compound multi-step task reliability decay and empirical 2026 MCP and routing verification gaps. Interactive source in interactive_graphics.zip (graphics/04.html).",
        540),
    9: (os.path.join(ORIG_DIR, "fig09_bangla_tokenisation.png"),
        "Figure 9. Legacy Frontier Tokenizers Impose a 5\u00d7 to 10\u00d7 Bangla Tax That Sovereign Adaptation Cuts to 1.18\u00d7: tokenisation cost premiums, surviving effective context capacity, and akshara-splitting rates. Interactive source in interactive_graphics.zip (graphics/05.html).",
        550),
    10: (os.path.join(NEW_DIR, "fig10_heritage_breaks.png"),
        "Figure 10. Post-Generative Heritage Audit: machine unlearning reversal under 2-epoch fine-tuning (ICML 2026 / Modulai RTT) and the 2026 multilateral benefit-sharing and AI capital gap on a logarithmic USD scale.",
        255),
    11: (os.path.join(NEW_DIR, "fig11_eu_trade_timeline.png"),
        "Figure 11. European Union Regulatory Compliance Activation Timeline (ESPR, DPP, PPWR, ECGT, and CBAM) versus Deferred Bangladesh LDC Graduation (2026\u20132030), derived from Table 4.",
        265),
    12: (os.path.join(ORIG_DIR, "fig12_garment_automation.png"),
        "Figure 12. Automation Threatens 34% to 75% of Garment Factory Roles, With Women Bearing Two-Thirds of Displacement: 1,500-worker RMG factory simulation across partial, advanced, and near-full automation tiers. Interactive source in interactive_graphics.zip (graphics/06.html).",
        460),
    13: (os.path.join(NEW_DIR, "fig13_synthesis_roadmap.png"),
        "Figure 13. Illustrative Architectural Schematic: Four Cross-Stack Feedback Loops and the Three-Phase Sovereign Operational Roadmap (2027\u20132035), synthesising Section 8 dynamics and Table 5 instruments.",
        295),
}

TABLE_CAPTIONS = [
    "Table 1. Summary matrix of the ten core KSCCN mega trends (2027\u20132035) and three horizon-expanding frontiers (2027\u20132040), with primary KSCCN mechanisms, late-2026 empirical anchors, and falsification conditions.",
    "Table 2. Post-quantum cryptographic standards and candidate schemes as of December 2026: hardness families, operational trade-offs, and Post-Post-Quantum Cryptography (PPQC) layering roles.",
    "Table 3. Four structural breaks identified in the KSCCN Semantic Sovereignty Volume III critical audit, with underlying mechanisms, late-2026 empirical anchors, and required architectural pivots.",
    "Table 4. European Union regulatory compliance instruments, key activation dates (2026\u20132030), and direct operational impact on Bangladesh ready-made garment (RMG) and jute exports.",
    "Table 5. Sequenced three-phase operational action agenda (2027\u20132035) across priority layers, concrete instruments, lead coalitions, and verifiable milestones.",
]

TABLE_COL_FRACS = [
    [0.05, 0.17, 0.10, 0.21, 0.24, 0.23],
    [0.16, 0.17, 0.15, 0.26, 0.26],
    [0.17, 0.26, 0.29, 0.28],
    [0.21, 0.34, 0.45],
    [0.16, 0.14, 0.27, 0.19, 0.24],
]

def dv(ch):
    return f'<font name="DejaVuSerif">{ch}</font>'

def format_math_and_inline(t):
    t = t.replace(r"\$2^{89}\$", "2<sup>89</sup>")
    t = t.replace(r"\$2^{105}\$", "2<sup>105</sup>")
    t = t.replace(r"\$2^{128}\$", "2<sup>128</sup>")
    t = t.replace(r"\$2^{\tilde{O}((\log q)^{2/3})}\$", f"2<sup>{dv('\u00d5')}((log <i>q</i>)<sup>2/3</sup>)</sup>")
    t = t.replace(r"\$R_q = \mathbb{Z}\_q\[X\]/(X^n+1)\$", f"<i>R</i><sub><i>q</i></sub> = {dv('\u2124')}<sub><i>q</i></sub>[<i>X</i>]/(<i>X</i><sup><i>n</i></sup> + 1)")
    t = t.replace(r"\$B/(2\sqrt{c})\$", f"<i>B</i>/(2{dv('\u221a')}<i>c</i>)")
    t = t.replace(r"\$\sqrt{B}\$", f"{dv('\u221a')}<i>B</i>")
    t = t.replace(r"\$B\$", "<i>B</i>")
    t = t.replace(r"\$k\$", "<i>k</i>")
    t = t.replace(r"\$c\$", "<i>c</i>")

    t = t.replace(r"\$", "$")
    t = t.replace(r"\>", ">").replace(r"\<", "<")
    t = t.replace(r"\_", "_").replace(r"\[", "[").replace(r"\]", "]")
    t = t.replace(r"\|", "|").replace(r"\~", "~")

    tag_map = {}
    def hold_tag(m):
        key = f"\x00TAG{len(tag_map)}\x00"
        tag_map[key] = m.group(0)
        return key
    t = re.sub(r"</?(?:sup|sub|i|b|font)(?:\s+[^>]*)?>", hold_tag, t)

    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    # Smart quotes BEFORE restoring HTML tags so attribute quotes stay straight!
    t = t.replace("---", "\u2014")
    t = re.sub(r'(^|[\s(\[\u2014>])"', '\\1\u201c', t)
    t = t.replace('"', "\u201d")

    # Render any non-cp1252 Unicode glyph (e.g., ā, ≤, ≥, →, ₹) via DejaVuSerif
    def _wrap_non_winansi(s):
        out = []
        for ch in s:
            try:
                ch.encode("cp1252")
                out.append(ch)
            except UnicodeEncodeError:
                out.append(dv(ch))
        return "".join(out)
    t = _wrap_non_winansi(t)
    t = t.replace("&lt;=", dv("\u2264")).replace("&gt;=", dv("\u2265"))

    for k, v in tag_map.items():
        t = t.replace(k, v)

    t = re.sub(r"\x60([^\x60]+)\x60", r'<font name="Courier" size="8.6">\1</font>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<i>\1</i>", t)
    return t.strip()

def make_figure(fig_num):
    path, caption, max_h = FIGURES[fig_num]
    with PILImage.open(path) as im:
        iw, ih = im.size
    w = FRAME_W
    h = w * (ih / iw)
    if h > max_h:
        h = max_h
        w = h * (iw / ih)
    img = Image(path, width=w, height=h)
    img.hAlign = "CENTER"
    return KeepTogether([Spacer(1, 5), img, Paragraph(caption, S["figcap"])])

def make_table(rows_raw, t_idx):
    head = rows_raw[0]
    body = rows_raw[1:]
    fracs = TABLE_COL_FRACS[t_idx]
    cw = [FRAME_W * f for f in fracs]
    data = [[Paragraph(format_math_and_inline(c), S["cellh"]) for c in head]]
    for r in body:
        row_cells = []
        for ci, c in enumerate(r):
            st = S["cellb"] if ci == 0 else S["cell"]
            row_cells.append(Paragraph(format_math_and_inline(c), st))
        data.append(row_cells)
    t = Table(data, colWidths=cw, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.3, PALE),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    for i in range(1, len(data)):
        style.append(("BACKGROUND", (0, i), (-1, i), white if i % 2 else ROWALT))
    t.setStyle(TableStyle(style))
    return [Spacer(1, 4), t, Paragraph(TABLE_CAPTIONS[t_idx], S["caption"])]

def parse_md_table(tbl_lines):
    rows = []
    for idx, ln in enumerate(tbl_lines):
        if idx == 1 and re.match(r"^\s*\|[\s\-:|]+\|\s*$", ln):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    return rows

def preprocess_text(raw):
    old_2024 = (
        "A 2025 Global Partners Digital / Global Network Initiative review documented how "
        "Bangladesh's pre-2025 digital governance featured recurrent network blackouts "
        "(including during the July\u2013August 2024 uprising) and broad warrantless powers under the Cyber Security Act."
    )
    new_2024 = (
        "A 2025 Global Partners Digital / Global Network Initiative review documented how "
        "Bangladesh's pre-2025 digital governance demonstrated central administrative capacity to coordinate "
        "network restrictions (including during the July\u2013August 2024 period) alongside broad statutory powers under the Cyber Security Act."
    )
    assert old_2024 in raw or new_2024 in raw, "Expected 2024 sentence not found"
    raw = raw.replace(old_2024, new_2024)

    raw = raw.replace(
        "this foresight paper establishes ten interlocking mega trends and three horizon-expanding frontiers",
        "this foresight paper\u2014written as the expanded mega-trends companion to *Ten Mega Predictions for Technology* "
        "(Mamun, 2026, DOI: 10.5281/zenodo.25754688)\u2014establishes ten interlocking mega trends and three horizon-expanding frontiers",
        1,
    )
    raw = raw.replace(
        "(reflecting listed corpus counts rather than works read in full for this synthesis).",
        "(reflecting listed corpus counts rather than works read in full for this synthesis; Figure 1).",
        1,
    )
    raw = raw.replace(
        "Rather than treating these domains as separate policy portfolios, KSCCN foresight binds them into a single five-stratum technology stack",
        "Rather than treating these domains as separate policy portfolios, KSCCN foresight binds them into a single five-stratum technology stack (Figure 2)",
        1,
    )
    raw = raw.replace(
        "Mapping the ten core mega trends alongside three horizon-expanding frontiers drawn from the broader corpus yields a falsifiable foresight architecture spanning 2027 through 2040.",
        "Mapping the ten core mega trends alongside three horizon-expanding frontiers drawn from the broader corpus yields a falsifiable foresight architecture spanning 2027 through 2040 (Figure 3 and Table 1).",
        1,
    )
    raw = raw.replace(
        "Meanwhile, multilateral and public-pool channels expose an acute capital-to-rhetoric gap.",
        "Meanwhile, multilateral and public-pool channels expose an acute capital-to-rhetoric gap (Figure 4).",
        1,
    )
    raw = raw.replace(
        "Industry forecasts from Mordor Intelligence value the edge AI hardware market at USD 30.74 billion in 2026",
        "As summarised in Figure 5, industry forecasts from Mordor Intelligence value the edge AI hardware market at USD 30.74 billion in 2026",
        1,
    )
    raw = raw.replace(
        "KSCCN's electro-thermal study of the Bangladesh Sovereign AI Factory (BSAIF) quantifies how tropical cooling design directly governs sovereign FX exposure",
        "KSCCN's electro-thermal study of the Bangladesh Sovereign AI Factory (BSAIF) quantifies how tropical cooling design directly governs sovereign FX exposure (Figure 6)",
        1,
    )
    raw = raw.replace(
        "The empirical record of 2026 underscores why algorithmic diversity is urgent rather than theoretical.",
        "The empirical record of 2026 underscores why algorithmic diversity is urgent rather than theoretical (Table 2 and Figure 7).",
        1,
    )
    raw = raw.replace(
        "Compounding active exploitation are the mathematics of multi-step reliability decay and the simultaneous erosion of network-perimeter trust.",
        "Compounding active exploitation are the mathematics of multi-step reliability decay and the simultaneous erosion of network-perimeter trust (Figure 8).",
        1,
    )
    raw = raw.replace(
        "Late-2026 empirical measurements show that semantic inequality is not merely rhetorical\u2014it is structurally encoded into subword tokenisation.",
        "Late-2026 empirical measurements show that semantic inequality is not merely rhetorical\u2014it is structurally encoded into subword tokenisation (Figure 9).",
        1,
    )
    raw = raw.replace(
        "Yet the corpus refuses naive techno-optimism. *Semantic Sovereignty, Volume III*",
        "Yet the corpus refuses naive techno-optimism. As detailed in Table 3 and visualised in Figure 10, *Semantic Sovereignty, Volume III*",
        1,
    )
    raw = raw.replace(
        "Simultaneously, factory automation is structurally compressing the low-skill manufacturing ladder.",
        "Simultaneously, factory automation is structurally compressing the low-skill manufacturing ladder (Figure 12), while European Union trade-compliance instruments activate well ahead of deferred LDC graduation (Table 4 and Figure 11).",
        1,
    )
    raw = raw.replace(
        "Translating these dynamics into executable policy for Bangladesh and Global South coalitions\u2014leveraging the critical 2027\u20132029 procurement and LDC-deferral window\u2014requires a three-phase operational sequence:",
        "Translating these dynamics into executable policy for Bangladesh and Global South coalitions\u2014leveraging the critical 2027\u20132029 procurement and LDC-deferral window\u2014requires a three-phase operational sequence (Table 5 and Figure 13):",
        1,
    )
    return raw

REFS = [
    "amcompute.com (2026) <i>GPU Financing Tracker</i> (data as of 1 December 2026). Available at: https://amcompute.com.",
    "Bangladesh Bank (2026) <i>Quarterly Review on Ready-Made Garments (RMG): FY26 Q4</i>. Dhaka: Bangladesh Bank.",
    "BSI \u2014 Federal Office for Information Security (2026) <i>Cryptographic Mechanisms: Recommendations and Key Lengths (TR-02102, September 2026 advisory on Classic McEliece)</i>. Bonn: BSI.",
    "Centre for Policy Dialogue (CPD) (2026) <i>Automation, Female Employment, and Structural Transition in Bangladesh\u2019s RMG Sector (2026\u20132041 Projection)</i>. Dhaka: CPD.",
    "Convention on Biological Diversity (CBD) (2026) <i>Cali Fund for the Fair and Equitable Sharing of Benefits from the Use of Digital Sequence Information on Genetic Resources: Contributions Update (26 October 2026)</i>. Montreal: Secretariat of the CBD.",
    "European Union (2023) <i>Regulation (EU) 2023/2854 of the European Parliament and of the Council (Data Act)</i>. Official Journal of the European Union.",
    "European Union (2026) <i>Commission Implementing Regulation (EU) 2026/1778 Establishing the Central Digital Product Passport Registry</i>, together with the Ecodesign for Sustainable Products Regulation (ESPR), Packaging and Packaging Waste Regulation (PPWR), Empowering Consumers Directive (ECGT), and Carbon Border Adjustment Mechanism (CBAM). Brussels: European Commission.",
    "Global Partners Digital and Global Network Initiative (2025) <i>Review of Digital Governance and Statutory Powers in Bangladesh</i>. London and Washington, DC: GPD/GNI.",
    "ImpactLab Global (2026) <i>Tracking Multilateral AI Capacity-Building Pledges Against UN Secretary-General Report A/80/817 (October 2026)</i>.",
    "Infocomm Media Development Authority (IMDA) Singapore (2026) <i>Singapore Standard SS 726:2026 \u2014 Tropical Data Centre Liquid Cooling Standard</i>. Singapore: Enterprise Singapore / IMDA.",
    "International Organization for Standardization (2026) <i>ISO/IEC 18033-2:2006/Amd 2:2026 \u2014 Information Technology \u2014 Security Techniques \u2014 Encryption Algorithms \u2014 Part 2: Asymmetric Ciphers (FrodoKEM)</i>. Geneva: ISO.",
    "Mamun, S.M. (2021) <i>Blockchains: Gaming and Collusion. A Reading in Political Economy</i>. Independently published. ISBN 9798461006020.",
    "Mamun, S.M. (2026) <i>A Comprehensive Retrospective Review of \u201cBlockchains: Gaming and Collusion\u201d in the Era of Technical Becoming</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22990529.",
    "Mamun, S.M. (2026) <i>A KSCCN Guide Map for AI Adoption in the Real Estate Sector: Sovereign AI, Edge Computing and Liquid AI</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.25637262.",
    "Mamun, S.M. (2026) <i>Agentic Cybersecurity, Quantum Substrates, and the Post-IP Gatekeeping Transition: A Comprehensive 2027 Projection under the KSCCN Protocol</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24993612.",
    "Mamun, S.M. (2026) <i>Architectures of Sovereign AI in the Neural Age: Epistemic Agency, Managed Interdependence, and the 2027 Horizon</i>. KSCCN teaching note. Available at: https://doi.org/10.5281/zenodo.24547226.",
    "Mamun, S.M. (2026) <i>Bangladesh Sovereign AI Factory (BSAIF): An Investment-Grade Architecture for Strategic Autonomy, Grid-Interactive Compute, and Post-LDC Competitiveness</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24597819.",
    "Mamun, S.M. (2026) <i>Beyond Post-Quantum Cryptography: Physical, Biological and Cyberpunk Forks of Information Security, 2027\u20132035 \u2014 A Predictive Idea Note</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22990278.",
    "Mamun, S.M. (2026) <i>Beyond the Standards: Cryptanalytic Frontiers, Algorithmic Diversity, and the Architecture of Post-Post-Quantum Cryptography (Volume II)</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24836717.",
    "Mamun, S.M. (2026) <i>Building, Not Borrowing: Financing Compute for the Developing World</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23766589.",
    "Mamun, S.M. (2026) <i>Co-Creating a Humane Trading Architecture: Enterprise, Innovation and the Bangladesh\u2013European Union Economic Partnership</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23743754.",
    "Mamun, S.M. (2026) <i>Cognitive and Semantic Sovereignty in the Global South: A Framework for Digital Non-Alignment and Epistemic Agency (Volume II)</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24299909.",
    "Mamun, S.M. (2026) <i>Cognitive Warfare and the Contest for Orientation: Statecraft, Epistemic Capture, and Tactical Grammar</i>. KSCCN Independent Volume II. Available at: https://doi.org/10.5281/zenodo.22989728.",
    "Mamun, S.M. (2026) <i>Computational Resurrection: The Convergence of Reinforcement Learning, Generative AI, and Epigraphy in the Decipherment and Revitalization of Linguistic Heritage</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22993936.",
    "Mamun, S.M. (2026) <i>Continuous Correction, Not Crisis Redesign: Contractual Confidence, Alternatives, and Regional Grids for Import-Dependent States after 2026</i>. KSCCN discussion paper. Available at: https://doi.org/10.5281/zenodo.23110871.",
    "Mamun, S.M. (2026) <i>Declaration on Sovereign AI for the Global South: Baseline Narrative Epistemology</i>. Revised Final Text circulated to partners, 29 December 2026. KSCCN.",
    "Mamun, S.M. (2026) <i>Digital Quantum Simulation of Scattering: Theories, Hardware, and Error Cancellation</i>. KSCCN teaching note. Available at: https://doi.org/10.5281/zenodo.23095011.",
    "Mamun, S.M. (2026) <i>Electro-Thermal Demand, Conventional Energy Supply, and Effective Descent for a Sovereign AI Factory in Bangladesh (2027\u20132035)</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24629430.",
    "Mamun, S.M. (2026) <i>Epistemic Sovereignty and Formal Ontology in Agent Evaluation Control Planes: A Comprehensive KSCCN Synthesis and Critical Audit of Nacra</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.25624326.",
    "Mamun, S.M. (2026) <i>Hybrid Epistemia and the Emergent Global Public Space: A Philosophical and Statesman\u2019s Survey of Meaningful Dialogue under Hybrid Intelligence</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22990314.",
    "Mamun, S.M. (2026) <i>Palimpsestic Sovereignty: Data Security, Memory Theft, and Cognitive Data Wars in the Long-Horizon Agentic Era</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24490333.",
    "Mamun, S.M. (2026) <i>Palimpsestic Sovereignty: The Security Trilemma, Data Warfare, and Data Security in the Long-Horizon Agentic Era</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24486905.",
    "Mamun, S.M. (2026) <i>Post-Quantum Cryptography, Residual Risk, and Crypto-Agility: Architecture for Assumption-Failure Survivability and 2027 Distributed-Asset Markets (Volume III)</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24849881.",
    "Mamun, S.M. (2026) <i>Quantum Memory and the Dual Clocks of Quantum Readiness: Specifications, Trends, Theories and Hypotheses in Hardware Scaling and Cryptographic Migration</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23379177.",
    "Mamun, S.M. (2026) <i>Regional Cooperation as Effective Descent: Continuous Correction, Energy-Output Dynamics, and Short-Term Diversification after the 2026 Strait of Hormuz Fracture</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24587228.",
    "Mamun, S.M. (2026) <i>Semantic Sovereignty and the Protection of Cultural Rights in the Age of Generative Artificial Intelligence: Digital Heritage as a Site of Meaning Production</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24752769.",
    "Mamun, S.M. (2026) <i>Semantic Sovereignty, Volume III: A Critical Audit of Volume I and an Architecture for Post-Generative Meaning Systems, 2026 to 2040</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24799447.",
    "Mamun, S.M. (2026) <i>Simulating Employment Displacement under Partial, Advanced and Near-Full AI and Automation Deployment in Bangladesh\u2019s Ready-Made Garment Factories: A Process-Level Model</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23282492.",
    "Mamun, S.M. (2026) <i>Sovereign AI for Jute: A Triple-Lock Architecture for Traceability, Carbon Mapping, Sustainability, Income Equity and Innovation in the Golden Fibre Sector</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24218888.",
    "Mamun, S.M. (2026) <i>Sovereign AI for Telecommunications Operators: Compute, Model, Data, and Cryptographic Sovereignty in the Transition to AI-Native 6G</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.25562471.",
    "Mamun, S.M. (2026) <i>Sovereign AI in Base of the Pyramid Markets: The Triple-Lock Blueprint for Bangladesh and the Global South \u2014 Compute Deserts, the Token Tax, EU Computational Cores and EW-AiRM Risk Governance</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23743748.",
    "Mamun, S.M. (2026) <i>Sovereign Intelligence or Perpetual Rental (Volume III): The Global South Compute Bank (GSCB) \u2014 Institutional Charter, Clearinghouse Mechanics, and Reserve Operations for Artificial Intelligence Equity</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23809598.",
    "Mamun, S.M. (2026) <i>Sovereign Intelligence or Perpetual Rental: Financial Engineering, Dual-Core Capital Architectures, and Governance De-Risking for Artificial Intelligence Equity in the Global South</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23767817.",
    "Mamun, S.M. (2026) <i>Sovereign Space for the Child: Digital Children\u2019s Rights under Artificial Intelligence and the Triple Lock of Sovereign AI</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22995425.",
    "Mamun, S.M. (2026) <i>Ten Mega Predictions for Technology: A KSCCN foresight paper drawn from the author\u2019s enquiries across sovereign AI, quantum security, trade, energy and cognitive statecraft</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.25754688.",
    "Mamun, S.M. (2026) <i>The Exhaustion of the Classical Development Toolkit: Aid Transfers, Export-Led Catch-Up and the Labour Ladder under Sovereign AI</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24125614.",
    "Mamun, S.M. (2026) <i>Tiny Models, Sovereign Edges: Epistemic Agency and Low-Resource Autonomy Beyond the Cloud</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24915733.",
    "Mamun, S.M. (2026) <i>Trustworthy AI Governance from a Bangladesh Perspective: Three Tests, and Four Ways for AI Safety Frameworks to Collaborate beyond Information Sharing</i>. KSCCN, IGF 2026 intervention. Available at: https://doi.org/10.5281/zenodo.25351365.",
    "Mamun, S.M. (2026) <i>What Must Happen for Q-Day to Arrive in August 2027? A Full Academic Enquiry into the Necessary Conditions, the Role of Chinese Power-Magnet-Energy Innovations, and a Probabilistic Prediction</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22990533.",
    "Mamun, S.M. and Umegbolu, O. (2026) <i>From Imported Intelligence to Managed Interdependence: The 2026 Artificial Intelligence Narrative for Africa and the Global South and the Ethical Architecture for 2027 and Beyond</i>. AIFAT / KSCCN. Available at: https://doi.org/10.5281/zenodo.25746525.",
    "Mordor Intelligence (2026) <i>Edge AI Hardware Market Size, Share and Forecast (2026\u20132031)</i>. Hyderabad: Mordor Intelligence.",
    "National Institute of Standards and Technology (NIST) (2024\u20132025) <i>Federal Information Processing Standards FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), and HQC Selection Announcement (11 March 2025)</i>. Gaithersburg, MD: US Department of Commerce.",
    "National Security Agency (NSA) (2026) <i>Immediate Actions to Push Toward Post-Quantum (PP-26-4956)</i>. Fort Meade, MD: NSA Cybersecurity Advisory.",
    "OWASP Foundation (2026) <i>OWASP Top 10 for Agentic Applications 2026 (ASI06: Memory &amp; Context Poisoning)</i>. Bel Air, MD: OWASP.",
    "United Nations General Assembly (2025\u20132026) <i>Resolutions A/RES/79/325 (Independent International Scientific Panel on AI and Global Dialogue on AI Governance) and A/RES/80/173 (Permanent Mandate of the Internet Governance Forum)</i>; and <i>Report of the Secretary-General A/80/817 (Global Fund on AI Capacity-Building)</i>. New York: United Nations.",
    "United Nations Human Rights Council (2025) <i>Digitalization of Cultural Heritage: Preserving Cultural Rights (A/HRC/58/60) and Resolution 58/4</i>. Geneva: OHCHR.",
    "World Bank (2026) <i>International Debt Report 2026</i>. Washington, DC: World Bank Group.",
    "Yole Group (2025\u20132026) <i>Edge AI Processors Market and Technology Monitor (2025\u20132031)</i>. Villeurbanne: Yole Group.",
]

FURTHER = [
    "Mamun, S.M. (2026) <i>Agentic AI in Cybersecurity: Dual-Use Dynamics, Expanded Attack Surfaces and the Governance Imperative</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24985225.",
    "Mamun, S.M. (2026) <i>Anatomical Review: Cryptographic Adaptation in the Quantum Era \u2014 Dissecting \u2018Q-Day Is the Wrong Question\u2019 (Volume I)</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22991402.",
    "Mamun, S.M. (2026) <i>Carbon Emissions, Carbon Borders and Carbon Replacement Finance for Jute: Life-Cycle Evidence, Border-Measure Exposure and the Financing Prospects of Substituting Jute for Fossil-Based Materials</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24146228.",
    "Mamun, S.M. (2026) <i>From Persuasion to Programmability: A Comparative Analysis of Traditional Psychological Operations and the Emerging Paradigm of Cognitive Warfare</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.22994085.",
    "Mamun, S.M. (2026) <i>From Promise to Practice, Volume II: Operationalising Interlocking AI Pathways, Empirical Calibration, and Contingency Statecraft in South Asia (2027\u20132035)</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.25070415.",
    "Mamun, S.M. (2026) <i>Post-Quantum Cryptography, Crypto-Agility, and the 2027 Market Response to Distributed Crypto Assets</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24833197.",
    "Mamun, S.M. (2026) <i>Post-Quantum Cryptography, Measured Transmission, and Sovereign Agency: Architecture for DPI-Scale Survivability under Partial-Assumption Failure (2028\u20132031)</i>. KSCCN Series on Post-Quantum Cryptography, Volume V. Available at: https://doi.org/10.5281/zenodo.24891878.",
    "Mamun, S.M. (2026) <i>The Cognitive Domain in Warfare and Statecraft: Fluid Institutionalism, Psychological Engineering and the Architecture of Modern Conflict</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23619789.",
    "Mamun, S.M. (2026) <i>The Sovereign Capability Compact: Re-Engineering Official Development Assistance for Research, Enterprise, and Sovereign AI in the Global South</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.24048235.",
    "Mamun, S.M. (2026) <i>The Topos of Contested Price and Energy Security: A Sheaf-Theoretic Analysis of Bangladesh and the 2026 Hormuz Disruption</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23305218.",
    "Mamun, S.M. (2026) <i>Volume VII: Sovereign and Global South Pathways: Selective Participation, Open Standards and Crypto-Agility under Dual Clocks</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23420785.",
    "Mamun, S.M. (2026) <i>Volume X: The Epistemological Arc: From Dual Clocks to Residual Risk, Molecular Entanglement and Sovereign Pathways</i>. KSCCN. Available at: https://doi.org/10.5281/zenodo.23424226.",
]

ORIG_IMG_TO_FIG = {
    "graphics/01.png": 2,
    "graphics/02.png": 4,
    "graphics/03.png": 6,
    "graphics/04.png": 8,
    "graphics/05.png": 9,
    "graphics/06.png": 12,
}

def build_story():
    raw = open(SRC, encoding="utf-8").read()
    raw = preprocess_text(raw)
    lines = raw.splitlines()

    st = [
        Paragraph(KICKER, S["kicker"]),
        Paragraph(TITLE, S["title"]),
        Paragraph(SUBTITLE, S["subtitle"]),
        HRFlowable(width="38%", thickness=0.6, color=NAVY, spaceBefore=6.6, spaceAfter=6, lineCap="round", hAlign="CENTER"),
        Paragraph(AUTHOR, S["author"]),
        Paragraph(f"ORCID: {ORCID}", S["author"]),
        Spacer(1, 3),
        Paragraph(f"Working Paper&nbsp;&nbsp;|&nbsp;&nbsp;{DATE}", S["meta"]),
        Paragraph(f"DOI: {DOI}", S["meta"]),
        Paragraph(COMPANION, S["meta"]),
        Spacer(1, 6),
        Paragraph("Abstract", S["h1"]),
    ]
    for p in ABSTRACT:
        st.append(Paragraph(p, S["body"]))

    t_idx = 0
    inserted_new = set()
    i = 0
    n = len(lines)
    while i < n:
        ln = lines[i].strip()
        if not ln:
            i += 1
            continue
        if ln.startswith("# "):
            i += 1
            continue
        if ln.startswith("## "):
            st.append(Paragraph(format_math_and_inline(ln[3:].strip()), S["h1"]))
            i += 1
            continue
        if ln.startswith("### "):
            st.append(Paragraph(format_math_and_inline(ln[4:].strip()), S["h2"]))
            i += 1
            continue
        m_img = re.match(r"^!\[([^\]]*)\]\((graphics/0[1-6]\.png)\)$", ln)
        if m_img:
            fig_num = ORIG_IMG_TO_FIG[m_img.group(2)]
            st.append(make_figure(fig_num))
            i += 1
            continue
        if ln.startswith("|"):
            tbl_lines = []
            while i < n and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i].strip())
                i += 1
            rows_raw = parse_md_table(tbl_lines)
            st.extend(make_table(rows_raw, t_idx))
            if t_idx == 0 and 3 not in inserted_new:
                st.append(make_figure(3))
                inserted_new.add(3)
            elif t_idx == 1 and 7 not in inserted_new:
                st.append(make_figure(7))
                inserted_new.add(7)
            elif t_idx == 2 and 10 not in inserted_new:
                st.append(make_figure(10))
                inserted_new.add(10)
            elif t_idx == 3 and 11 not in inserted_new:
                st.append(make_figure(11))
                inserted_new.add(11)
            elif t_idx == 4 and 13 not in inserted_new:
                st.append(make_figure(13))
                inserted_new.add(13)
            t_idx += 1
            continue

        st.append(Paragraph(format_math_and_inline(ln), S["body"]))

        if 1 not in inserted_new and "organises 1,395 catalogued works into 23 themes" in ln:
            st.append(make_figure(1))
            inserted_new.add(1)
        if 5 not in inserted_new and "value the edge AI hardware market at USD 30.74 billion in 2026" in ln:
            st.append(make_figure(5))
            inserted_new.add(5)

        i += 1

    assert t_idx == 5, f"Expected 5 tables, got {t_idx}"
    assert inserted_new == {1, 3, 5, 7, 10, 11, 13}, f"Missing new figures: {inserted_new}"

    st.append(Paragraph("References", S["h1"]))
    for r in REFS:
        st.append(Paragraph(r, S["ref"]))

    st.append(Paragraph("Further sources consulted", S["h2"]))
    for f in FURTHER:
        st.append(Paragraph(f, S["ref"]))

    st.append(Spacer(1, 8))
    st.append(HRFlowable(width="100%", thickness=0.4, color=PALE, spaceBefore=0, spaceAfter=6, lineCap="round"))
    st.append(Paragraph("The views expressed are those of the author.", S["endnote"]))
    return st

def on_page(c, doc):
    c.saveState()
    c.setFillColor(WMARK)
    c.setFillAlpha(0.16)
    c.setFont("Times-Bold", 118)
    c.translate(PW / 2, PH / 2)
    c.rotate(52)
    w = c.stringWidth("KSC", "Times-Bold", 118)
    c.drawString(-w / 2, -18, "KSC")
    c.restoreState()

    c.saveState()
    x0, x1 = LM, PW - RM
    c.setStrokeColor(NAVY)
    c.setLineWidth(1.1)
    c.line(x0, PH - 12.5 * mm, x1, PH - 12.5 * mm)
    c.setStrokeColor(PALE)
    c.setLineWidth(0.3)
    c.line(x0, PH - 13.4 * mm, x1, PH - 13.4 * mm)
    c.setFillColor(NAVY)
    c.setFont("Times-Bold", 8)
    c.drawString(x0, 812.9764, "KSCCN")
    c.setFont("Times-Italic", 8)
    c.drawRightString(x1, 812.9764, RUNNING)

    c.setStrokeColor(NAVY)
    c.setLineWidth(0.8)
    c.line(x0, 12 * mm, x1, 12 * mm)
    c.setFont("Times-Bold", 9)
    c.drawCentredString(PW / 2, 7.2 * mm, "KSCCN")
    c.setFont("Times-Roman", 8)
    c.setFillColor(MUTED)
    c.drawString(x0, 7.2 * mm, "Mamun")
    c.drawRightString(x1, 7.2 * mm, str(doc.page))
    c.restoreState()

def build():
    doc = BaseDocTemplate(
        OUT,
        pagesize=A4,
        leftMargin=LM,
        rightMargin=RM,
        topMargin=TM,
        bottomMargin=BM,
        title=TITLE,
        author=AUTHOR,
        creator="KSCCN",
        subject=f"KSCCN working paper. ORCID {ORCID}. DOI: {DOI}.",
    )
    frame = Frame(LM, BM, PW - LM - RM, PH - TM - BM, id="body")
    doc.addPageTemplates([PageTemplate(id="ksccn", frames=[frame], onPage=on_page)])
    doc.build(build_story())

    blob = open(OUT, "rb").read()
    print(f"Built {OUT} ({len(blob):,} bytes) with DOI {DOI}")

if __name__ == "__main__":
    build()
