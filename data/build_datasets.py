#!/usr/bin/env python3
"""Regenerate CSV datasets from the published paper's figures, tables and source text.
Requires Python 3 and Node.js."""
import ast, csv, json, re, subprocess, html
from pathlib import Path

DATA = Path(__file__).resolve().parent
ROOT = DATA.parent
I = json.loads(subprocess.check_output(["node", str(ROOT/"source"/"extract_interactive.js")]))
P, M = "polish_figures.py", "make_new_figures.py"
trees = {f: ast.parse((ROOT/"source"/f).read_text()) for f in (P, M)}

class Colors(ast.NodeTransformer):
    def visit_Name(self, n):
        if n.id in {"NAVY","SLATE","TEAL","BLUE","AMBER","CRIMSON","GREEN","PURPLE","GRAY"}:
            return ast.copy_location(ast.Constant(n.id), n)
        return n

def func(fn, script):
    return next(n for n in trees[script].body if isinstance(n, ast.FunctionDef) and n.name == fn)

def get(fn, var, script=P):
    for n in ast.walk(func(fn, script)):
        if isinstance(n, ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0], ast.Name) and n.targets[0].id==var:
            v=n.value
            if isinstance(v, ast.Subscript): v=v.value
            v=ast.parse(ast.unparse(v),mode="eval")
            return ast.literal_eval(Colors().visit(v).body)
    raise KeyError((fn,var))

catalog=[]
def save(name, rows, figure, source, units, note=""):
    assert rows
    cols=list(rows[0].keys())
    for r in rows:
        for k in r:
            if k not in cols: cols.append(k)
    cols=[c for c in cols if c!="_src"]
    cols.append("source")
    if note: cols.append("notes")
    with open(DATA/name,"w",newline="",encoding="utf-8") as fh:
        w=csv.DictWriter(fh,fieldnames=cols,lineterminator="\n")
        w.writeheader()
        for row in rows:
            r=dict(row)
            r["source"]=r.pop("_src",source)
            if note: r["notes"]=note
            w.writerow({k:("" if r.get(k) is None else r.get(k)) for k in cols})
    catalog.append(dict(file=name,rows=len(rows),figure=figure,source=source,units=units,note=note))

def flat(s): return " ".join(s.split())
doi="10.5281/zenodo.25755330"
paper="Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/"+doi

save("fig01_corpus_architecture.csv",
 [dict(theme=a,works=b,category=c,total_corpus_works=1395,share_of_corpus_pct=round(b/1395*100,2)) for a,b,c in get("fig_corpus","items")],
 "Figure 1","KSCCN Thematic Publication List (24 December 2026), Section 1",
 "works: count of catalogued works; share_of_corpus_pct: percent")

stack=[(5,"Economy and governance","Verified trade proof; tested exits and governance floors"),
 (4,"Meaning and heritage","Semantic sovereignty; cultural knowledge vaults"),
 (3,"Security and time","Quantum dual clocks; crypto-agility; agent memory control"),
 (2,"Sovereign edge","Capable tiny models; AI-native edge networks"),
 (1,"Capital and energy base","Bankable pooled compute; grid and liquid cooling")]
triads=[("Material Triad","Compute, episteme, institution"),
 ("Civic Triad","Autonomy, agency, and franchise against algorithmic conditioning"),
 ("Public Triad","Authority, responsibility, and accountability")]
save("fig02_sovereign_technology_stack.csv",
 [dict(order_from_base=n,element_type="Stratum",element=a,description=b) for n,a,b in stack]+
 [dict(order_from_base="",element_type="Triple-Lock triad",element=a,description=b) for a,b in triads],
 "Figure 2","interactive/01.html (embedded diagram image); "+paper,
 "Conceptual categories; order_from_base: ordinal layer",
 "Transcribed from the diagram image and the paper's description of the Triple-Lock; this graphic contains no numeric data arrays. Overall frame: Managed Interdependence (2027–2035).")

s3="Table 1 & Sections 2–7; "+paper
save("fig03_horizon_timeline.csv",
 [dict(trend_id=a.split(":",1)[0],trend=a.split(":",1)[1].strip(),category="Horizon-expanding frontier" if a.startswith("Frontier") else "Core mega trend",start_year=s,end_year=e) for a,s,e,c in get("fig_timeline","rows")[::-1]],
 "Figure 3",s3,"Calendar years")
save("fig03_compliance_milestones.csv",[
 dict(milestone="EU Data Act",date_label="January 2027",plot_position_decimal_year=2027.05),
 dict(milestone="LDC graduation",date_label="November 2029",plot_position_decimal_year=2029.85),
 dict(milestone="EU CSW-CERTEX",date_label="2030",plot_position_decimal_year=2030.6)],
 "Figure 3",s3,"date_label: stated date; plot_position_decimal_year: approximate plotting coordinate")

s4="AMCompute GPU Financing Tracker; Communications Today (IndiaAI / GPU Rental Price Index); CoderLegion (Sovereign AI Empirical Stress-Test); Impact Lab Global (UN AI Fund Analysis)"
d=I["02"]
save("fig04_gpu_financing.csv",
 [dict(entity=x["entity"],financing=x["detail"],amount_usd_billion=x["amount"],first_investment_grade_a3=str(x["isIG"]).lower(),structure=x["structure"]) for x in d["topGpuLoans"]],
 "Figure 4","AMCompute GPU Financing Tracker","amount_usd_billion: USD billions",
 "Closed through December 2026; headline commitments including undrawn credit.")
save("fig04_gpu_rental_rates.csv",
 [dict(gpu=x["gpu"],indiaai_inr_per_gpu_hour=x["indiaai"],global_median_inr_per_gpu_hour=x["global_median"],discount_pct=x["discount_pct"],inr_per_usd=92.32) for x in d["gpuRates"]],
 "Figure 4","Communications Today (IndiaAI / GPU Rental Price Index)",
 "INR per GPU-hour; discount_pct: percent; inr_per_usd: INR per 1 USD",
 "December 2026; pre-GST and pre-40% subsidy.")
save("fig04_financing_indicators.csv",
 [dict(indicator=x["label"],value_as_reported=x["value"],context=x["sub"],highlighted_as_alert=str(x["alert"]).lower()) for x in d["kpiCards"]],
 "Figure 4",s4,"Mixed units, retained as displayed in value_as_reported")

s5="Mordor Intelligence (2026) and Yole Group (2025/2026), as cited in Section 2 (Mega Trend 2)"
bars={}
for n in ast.walk(func("fig_edge_market",P)):
 if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ("b1","b2","bars2"):
  bars[n.targets[0].id]=ast.literal_eval(n.value.args[1])
edge=[]
for j,(m,src0,yr) in enumerate([("Edge AI Hardware","Mordor Intelligence (2026)",2026),("Edge AI Processors","Yole Group (2025/2026)",2025)]):
 edge += [dict(market=m,year=yr,estimate_type="Baseline",market_value_usd_billion=bars["b1"][j],_src=src0),
          dict(market=m,year=2031,estimate_type="Forecast",market_value_usd_billion=bars["b2"][j],_src=src0)]
save("fig05_edge_ai_market.csv",edge,"Figure 5",s5,"year: calendar year; market_value_usd_billion: USD billions")
ranges=[(55,60,"55%–60%"),(60,"",">60%"),(90,"",">90%")]
save("fig05_silicon_concentration.csv",
 [dict(segment=flat(c),plotted_share_pct=v,range_low_pct=rg[0],range_high_pct=rg[1],reported_share=rg[2]) for c,v,rg in zip(get("fig_edge_market","chokepoints"),bars["bars2"],ranges)],
 "Figure 5",s5,"Percent of global market or supply",
 "For >60% and >90%, the plotted values are the reported thresholds; only lower bounds are reported.")

s6="Nepal Economic Forum; IMDA Singapore (SS 726:2026); Prothom Alo; Centre for Policy Dialogue (CPD); The Daily Star"
d=I["03"]
save("fig06_cooling_electricity.csv",
 [dict(cooling_system=x["labelMain"],annual_gross_electricity_mwh=x["mwh"],implied_pue_range=x["labelSub"].replace("Implied PUE ",""),it_nameplate_capacity_mw=10) for x in d["electricityData"]],
 "Figure 6",s6,"annual_gross_electricity_mwh: MWh/year; PUE: dimensionless ratio; capacity: MW",
 "Modelled steady state for a 10 MW IT factory.")
save("fig06_pue_by_load.csv",
 [dict(cooling_system=x["labelMain"],it_load_factor_pct=int(p["lf"].split("%")[0]),power_usage_effectiveness=p["pue"]) for x in d["electricityData"] for p in x["pueByLoad"]],
 "Figure 6",s6,"it_load_factor_pct: percent; power_usage_effectiveness: dimensionless ratio")
save("fig06_lng_cost_sensitivity.csv",
 [dict(price_regime=x["regimeMain"],lng_price_usd_per_mmbtu=x["price"],liquid_cooling_cost_usd_million_per_year=x["liquidUsdM"],air_cooling_cost_usd_million_per_year=x["airUsdM"],foreign_exchange_saved_usd_million_per_year=x["fxSavedM"],ccgt_heat_rate_mmbtu_per_mwh=7.0) for x in d["lngData"]],
 "Figure 6",s6,"USD/MMBtu; USD millions/year; MMBtu/MWh",
 "Marginal annual imported LNG fuel cost, assuming a 7.0 MMBtu/MWh combined-cycle gas turbine.")
save("fig06_energy_indicators.csv",[
 dict(indicator="Bangladesh Energy Import Share",value_as_reported="62.5%",context="Outpaced efficiency 2.4:1"),
 dict(indicator="Annual Liquid Cooling Savings",value_as_reported="34,847 MWh",context="30.9% cut (1.45× Air/Liquid)"),
 dict(indicator="Projected 2035 National DC Load",value_as_reported="2.76–3.79 TWh",context="2.7%–3.7% of 2026 grid"),
 dict(indicator="BBIN 40 MW Hydro Share",value_as_reported="0.145%",context="Halted by Aug 2026 flood")],
 "Figure 6",s6,"Mixed units, retained as displayed in value_as_reported","Transcribed from the indicator cards in interactive/03.html.")

s7="Table 2 (NIST FIPS 203/204/205, HQC selection Mar 2025, ISO/IEC 18033-2 Amd 2:2026, BSI Sep 2026)"
save("fig07_pqc_schemes.csv",
 [dict(scheme=a,hardness_family=b,status_december_2026=c,ppqc_layering_role=e) for a,b,c,e,_ in get("fig_pqc_matrix","schemes",M)[::-1]],
 "Figure 7",s7,"Categorical")
save("fig07_pqc_artifact_sizes.csv",
 [dict(algorithm=flat(a),minimum_size_bytes=b,maximum_size_bytes=c) for a,b,c in zip(get("fig_pqc_matrix","size_labels",M),get("fig_pqc_matrix","mins",M),get("fig_pqc_matrix","maxs",M))],
 "Figure 7",s7,"Bytes","ECDSA is approximately 64 bytes, as shown in Table 2.")

s8="CoderLegion (Sovereign AI for the 2027 Horizon, 2026); arXiv (Cross-Framework MCP Tool-Poisoning & MCPTox Audit, 2026); CoderLegion (Why IP-Based Gatekeeping Is Collapsing, 2026)"
d=I["04"]
save("fig08_agent_reliability.csv",
 [dict(series_id=x["id"],series=x["label"],error_rate_per_step=x["rate"],agent_steps=n,task_completion_probability_pct=round((1-x["rate"])**n*100,6),highlighted_checkpoint=str(n in d["checkpoints"]).lower()) for x in d["series"] for n in range(1,21)],
 "Figure 8","CoderLegion (Sovereign AI for the 2027 Horizon, 2026); computed in interactive/04.html",
 "error_rate_per_step: probability (0–1); agent_steps: count; task_completion_probability_pct: percent",
 "Model: P(success) = (1 − e)^n × 100.")
save("fig08_security_substrate.csv",
 [dict(metric=x["metric"],category=x["category"],measured_failure_or_unprotected_pct=x["value"],range_low_pct=x.get("rangeLow",""),range_high_pct=x.get("rangeHigh",""),summary=x["note"],detail=x["detail"]) for x in d["substrateData"]],
 "Figure 8",s8,"Percent")
save("fig08_runtime_latency.csv",[
 dict(control="Inline local policy guardrails",approximate_latency_ms=90),
 dict(control="External LLM-as-judge",approximate_latency_ms=2000)],
 "Figure 8",s8,"Milliseconds","Approximate values transcribed from the annotation in interactive/04.html.")

save("fig09_bangla_tokenisation.csv",[
 dict(tokenizer_id=x["id"],tokenizer=x["name"],vocabulary_label=x["meta"],vocabulary_size_tokens=int(x["vocabExact"].replace(",","")),
 tokenization_premium=x["premium"],effective_context_retained_pct=x["context_pct"],quadratic_attention_cost_multiplier=x["quad_x"],
 aksharas_fractured_pct=x["akshara_cut_pct"],subchar_pct=x["subchar_pct"],bangla_tokens_per_word=x["bangla_tpw"],
 english_tokens_per_word=x["english_tpw"],bangla_bytes_per_token=x["bytes_per_token"]) for x in I["05"]["DATA"]],
 "Figure 9","Bangla Tokenizer Audit (arXiv:2612.21574, 2026); quadratic attention multiplier (premium squared) and effective context capacity (1 / premium) derived from audited tokenization premiums",
 "Tokens; tokens per word; bytes per token; percent; ratios relative to English = 1.0",
 "subchar_pct retains the original embedded field name; the graphic does not display a separate label or definition for that field.")

save("fig10_unlearning.csv",
 [dict(stage_order=i,stage=flat(a),stem_benchmark_accuracy_pct=b) for i,(a,b) in enumerate(zip(get("fig_heritage_breaks","stages"),get("fig_heritage_breaks","accs")),1)],
 "Figure 10","ICML 2026 / Modulai RTT; Table 3 & Introduction","Percent")
save("fig10_funding_gap.csv",
 [dict(measure=flat(a),amount_usd=int(b)) for a,b in zip(get("fig_heritage_breaks","fund_labels"),get("fig_heritage_breaks","fund_vals"))],
 "Figure 10","Table 3 & Introduction (ICML 2026 / Modulai RTT; CBD Cali Fund Oct 2026; ImpactLab Global Oct 2026; amcompute.com Dec 2026)",
 "USD","Combines actual funding, targets, a heritage benchmark and cumulative private debt, as labelled.")

save("fig11_eu_trade_timeline.csv",[
 dict(event=("ESPR Medium Firms; CSW-CERTEX; PPWR 100% Recyclable" if a.startswith("ESPR Medium") else a.split("\n")[0]),
 timeline_label=" / ".join(a.split("\n")),plot_position_decimal_year=y)
 for y,a,c,l,xt in get("fig_eu_trade_timeline","events",M)],
 "Figure 11","Table 4 & Section 6 (Mega Trend 9); "+paper,
 "plot_position_decimal_year: approximate plotting coordinate; dates are retained in timeline_label",
 "The figure also shades 2027–2029 as the critical sovereign traceability and preparation window.")

s12="Bangladesh Bank (FY26 Q4 RMG Review); Business Journal / EPB; Prothom Alo (UNGA LDC Deferment); Centre for Policy Dialogue (CPD); CoderLegion Factory Process Simulation"
save("fig12_garment_automation.csv",[
 dict(scenario=x["title"],scenario_description=x["sub"],total_workers=1500,displaced_women=x["displaced_women"],displaced_men=x["displaced_men"],
 retained_workers=x["retained"],total_displaced=x["total_displaced"],total_displaced_pct=x["total_displaced_pct"],women_share_of_displaced_pct=x["women_share_displaced_pct"]) for x in I["06"]["factoryScenarios"]],
 "Figure 12","CoderLegion Factory Process Simulation; Centre for Policy Dialogue (CPD)",
 "Workers: count; columns ending in _pct: percent","Process-level simulation of a 1,500-worker ready-made garment factory.")
save("fig12_trade_indicators.csv",[
 dict(indicator="FY25-26 RMG Export Share",value_as_reported="80.6%",context="$38.70B–$38.97B (~49.3% to EU)"),
 dict(indicator="Workers per $1M Exports",value_as_reported="220 → 90",context="59.1% labour intensity drop (2010–24)"),
 dict(indicator="Revised LDC Graduation",value_as_reported="Nov 2029",context="Deferred 3 yrs; EU DPP/PPWR live now"),
 dict(indicator="Macro Jobs at Risk (2041)",value_as_reported="1.22M",context="Up to 60% of female RMG jobs (CPD)")],
 "Figure 12",s12,"Mixed units, retained as displayed in value_as_reported","Transcribed from the indicator cards in interactive/06.html.")

s13="Section 8 (Compounding Dynamics) and Table 5; "+paper
loops=get("fig_synthesis_schematic","loops"); phases=get("fig_synthesis_schematic","phases")
save("fig13_synthesis_roadmap.csv",
 [dict(element_type="Cross-stack feedback loop",element=a,description=flat(b)) for a,b,c,y in loops]+
 [dict(element_type="Operational roadmap phase",element=a,description=" | ".join(x.lstrip("• ").strip() for x in b.split("\n"))) for a,b,c,y in phases],
 "Figure 13",s13,"Conceptual elements and phases (calendar years in phase labels)","Illustrative architectural schematic.")

arrows=[]
for n in ast.walk(func("fig_synthesis_schematic",P)):
 if isinstance(n,ast.For):
  try:
   v=ast.literal_eval(Colors().visit(n.iter))
   if isinstance(v,list) and v and len(v[0])==3 and isinstance(v[0][0],tuple): arrows=v
  except Exception: pass
assert len(arrows)==6
def locate(y,arr):
 return min(arr,key=lambda x:abs((x[-1]+(.48 if arr is loops else .69))-y))[0]
ar=[dict(from_element=locate(y0,loops),to_element=locate(y1,phases)) for (x0,y0),(x1,y1),c in arrows]
ar += [dict(from_element=a[0],to_element=b[0]) for a,b in zip(phases,phases[1:])]
save("fig13_synthesis_connections.csv",ar,"Figure 13",s13,"Directed connections","Arrows drawn in the illustrative schematic.")

def clean(s):
 s=re.sub(r"<br\s*/?>"," ",s)
 s=re.sub(r"</?(?:b|i|em|strong|sup|sub|code)>","",s)
 s=re.sub(r"\*\*(.*?)\*\*",r"\1",s)
 s=s.replace(chr(96),"")
 s=re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])",r"\1",s)
 return html.unescape(s).strip()
text=(ROOT/"source_text"/"paper_source.md").read_text()
tables=[];cur=[]
for line in text.splitlines()+[""]:
 if line.strip().startswith("|"):cur.append(line)
 elif cur:
  tables.append(cur);cur=[]
assert len(tables)==5
colnames=[
 ["number","mega_trend_or_frontier","horizon","primary_ksccn_mechanism","late_2026_empirical_anchor","falsification_condition"],
 ["standard_or_scheme","mathematical_hardness_family","status_december_2026","operational_role_and_trade_off","ppqc_layering_role"],
 ["structural_break","underlying_mechanism","late_2026_empirical_anchor","required_architectural_pivot"],
 ["eu_regulatory_instrument","key_activation_or_compliance_dates","operational_impact_on_bangladesh_rmg_and_jute"],
 ["phase_and_window","priority_layer","concrete_operational_instrument","primary_lead_or_coalition","verifiable_milestone_or_kpi"]]
tnames=["mega_trends","post_quantum_cryptography","semantic_sovereignty_breaks","eu_regulatory_compliance","operational_action_agenda"]
tun=["Calendar-year horizons; descriptive text","Bytes and algorithm descriptions within text","Descriptive text with reported empirical values","Calendar dates and descriptive text","Calendar-year phases; descriptive instruments and milestones"]
for i,tb in enumerate(tables):
 rows=[]
 for j,line in enumerate(tb[1:],1):
  if j==1 and re.match(r"^\s*\|[\s\-:|]+\|\s*$",line):continue
  cells=[clean(c) for c in line.strip().strip("|").split("|")]
  assert len(cells)==len(colnames[i])
  rows.append(dict(zip(colnames[i],cells)))
 save(f"table{i+1}_{tnames[i]}.csv",rows,f"Table {i+1}",f"{paper}, Table {i+1}",tun[i])

q=chr(96)
ordered=sorted(catalog,key=lambda c:(c["file"].startswith("table"),c["file"]))
lines=["# Datasets","",f"Data extracted from [Sovereign Statecraft in the Neural Age](https://doi.org/{doi}).","",
 f"{len(catalog)} UTF-8 CSV files. Row counts exclude the header. Every CSV has a source column. Figures are numbered as in the published PDF.","",
 "Values, including forecasts and author-defined models, reproduce those reported in the paper. Empty cells mean the source did not specify a value.","",
 "| File | Rows | Figure or table | Sources | Units |","|---|---:|---|---|---|"]
for c in ordered:
 lines.append(f'| {q}{c["file"]}{q} | {c["rows"]} | {c["figure"]} | {c["source"]} | {c["units"]} |')
lines+=["","## Notes",""]
for c in ordered:
 if c["note"]:lines.append(f'- {q}{c["file"]}{q}: {c["note"]}')
fence=q*3
lines+=["","## Rebuild","","From the repository root (Python 3 and Node.js):","",fence+"bash","python3 data/build_datasets.py",fence,"",
 "The script reads interactive/*.html, the plotting scripts in source/, and the tables in source_text/paper_source.md.","",
 "Licence: CC BY 4.0. Cite the paper and retain attribution to the underlying sources.",""]
(DATA/"README.md").write_text("\n".join(lines))
print(len(catalog),"datasets")
for c in catalog:print(c["file"],c["rows"])
