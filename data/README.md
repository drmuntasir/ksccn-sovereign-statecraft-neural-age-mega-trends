# Datasets

Data extracted from [Sovereign Statecraft in the Neural Age](https://doi.org/10.5281/zenodo.25755330).

31 UTF-8 CSV files. Row counts exclude the header. Every CSV has a source column. Figures are numbered as in the published PDF.

Values, including forecasts and author-defined models, reproduce those reported in the paper. Empty cells mean the source did not specify a value.

| File | Rows | Figure or table | Sources | Units |
|---|---:|---|---|---|
| `fig01_corpus_architecture.csv` | 16 | Figure 1 | KSCCN Thematic Publication List (24 December 2026), Section 1 | works: count of catalogued works; share_of_corpus_pct: percent |
| `fig02_sovereign_technology_stack.csv` | 8 | Figure 2 | interactive/01.html (embedded diagram image); Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330 | Conceptual categories; order_from_base: ordinal layer |
| `fig03_compliance_milestones.csv` | 3 | Figure 3 | Table 1 & Sections 2–7; Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330 | date_label: stated date; plot_position_decimal_year: approximate plotting coordinate |
| `fig03_horizon_timeline.csv` | 13 | Figure 3 | Table 1 & Sections 2–7; Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330 | Calendar years |
| `fig04_financing_indicators.csv` | 4 | Figure 4 | AMCompute GPU Financing Tracker; Communications Today (IndiaAI / GPU Rental Price Index); CoderLegion (Sovereign AI Empirical Stress-Test); Impact Lab Global (UN AI Fund Analysis) | Mixed units, retained as displayed in value_as_reported |
| `fig04_gpu_financing.csv` | 5 | Figure 4 | AMCompute GPU Financing Tracker | amount_usd_billion: USD billions |
| `fig04_gpu_rental_rates.csv` | 3 | Figure 4 | Communications Today (IndiaAI / GPU Rental Price Index) | INR per GPU-hour; discount_pct: percent; inr_per_usd: INR per 1 USD |
| `fig05_edge_ai_market.csv` | 4 | Figure 5 | Mordor Intelligence (2026) and Yole Group (2025/2026), as cited in Section 2 (Mega Trend 2) | year: calendar year; market_value_usd_billion: USD billions |
| `fig05_silicon_concentration.csv` | 3 | Figure 5 | Mordor Intelligence (2026) and Yole Group (2025/2026), as cited in Section 2 (Mega Trend 2) | Percent of global market or supply |
| `fig06_cooling_electricity.csv` | 2 | Figure 6 | Nepal Economic Forum; IMDA Singapore (SS 726:2026); Prothom Alo; Centre for Policy Dialogue (CPD); The Daily Star | annual_gross_electricity_mwh: MWh/year; PUE: dimensionless ratio; capacity: MW |
| `fig06_energy_indicators.csv` | 4 | Figure 6 | Nepal Economic Forum; IMDA Singapore (SS 726:2026); Prothom Alo; Centre for Policy Dialogue (CPD); The Daily Star | Mixed units, retained as displayed in value_as_reported |
| `fig06_lng_cost_sensitivity.csv` | 3 | Figure 6 | Nepal Economic Forum; IMDA Singapore (SS 726:2026); Prothom Alo; Centre for Policy Dialogue (CPD); The Daily Star | USD/MMBtu; USD millions/year; MMBtu/MWh |
| `fig06_pue_by_load.csv` | 8 | Figure 6 | Nepal Economic Forum; IMDA Singapore (SS 726:2026); Prothom Alo; Centre for Policy Dialogue (CPD); The Daily Star | it_load_factor_pct: percent; power_usage_effectiveness: dimensionless ratio |
| `fig07_pqc_artifact_sizes.csv` | 4 | Figure 7 | Table 2 (NIST FIPS 203/204/205, HQC selection Mar 2025, ISO/IEC 18033-2 Amd 2:2026, BSI Sep 2026) | Bytes |
| `fig07_pqc_schemes.csv` | 7 | Figure 7 | Table 2 (NIST FIPS 203/204/205, HQC selection Mar 2025, ISO/IEC 18033-2 Amd 2:2026, BSI Sep 2026) | Categorical |
| `fig08_agent_reliability.csv` | 80 | Figure 8 | CoderLegion (Sovereign AI for the 2027 Horizon, 2026); computed in interactive/04.html | error_rate_per_step: probability (0–1); agent_steps: count; task_completion_probability_pct: percent |
| `fig08_runtime_latency.csv` | 2 | Figure 8 | CoderLegion (Sovereign AI for the 2027 Horizon, 2026); arXiv (Cross-Framework MCP Tool-Poisoning & MCPTox Audit, 2026); CoderLegion (Why IP-Based Gatekeeping Is Collapsing, 2026) | Milliseconds |
| `fig08_security_substrate.csv` | 5 | Figure 8 | CoderLegion (Sovereign AI for the 2027 Horizon, 2026); arXiv (Cross-Framework MCP Tool-Poisoning & MCPTox Audit, 2026); CoderLegion (Why IP-Based Gatekeeping Is Collapsing, 2026) | Percent |
| `fig09_bangla_tokenisation.csv` | 7 | Figure 9 | Bangla Tokenizer Audit (arXiv:2612.21574, 2026); quadratic attention multiplier (premium squared) and effective context capacity (1 / premium) derived from audited tokenization premiums | Tokens; tokens per word; bytes per token; percent; ratios relative to English = 1.0 |
| `fig10_funding_gap.csv` | 7 | Figure 10 | Table 3 & Introduction (ICML 2026 / Modulai RTT; CBD Cali Fund Oct 2026; ImpactLab Global Oct 2026; amcompute.com Dec 2026) | USD |
| `fig10_unlearning.csv` | 3 | Figure 10 | ICML 2026 / Modulai RTT; Table 3 & Introduction | Percent |
| `fig11_eu_trade_timeline.csv` | 10 | Figure 11 | Table 4 & Section 6 (Mega Trend 9); Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330 | plot_position_decimal_year: approximate plotting coordinate; dates are retained in timeline_label |
| `fig12_garment_automation.csv` | 3 | Figure 12 | CoderLegion Factory Process Simulation; Centre for Policy Dialogue (CPD) | Workers: count; columns ending in _pct: percent |
| `fig12_trade_indicators.csv` | 4 | Figure 12 | Bangladesh Bank (FY26 Q4 RMG Review); Business Journal / EPB; Prothom Alo (UNGA LDC Deferment); Centre for Policy Dialogue (CPD); CoderLegion Factory Process Simulation | Mixed units, retained as displayed in value_as_reported |
| `fig13_synthesis_connections.csv` | 8 | Figure 13 | Section 8 (Compounding Dynamics) and Table 5; Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330 | Directed connections |
| `fig13_synthesis_roadmap.csv` | 7 | Figure 13 | Section 8 (Compounding Dynamics) and Table 5; Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330 | Conceptual elements and phases (calendar years in phase labels) |
| `table1_mega_trends.csv` | 13 | Table 1 | Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330, Table 1 | Calendar-year horizons; descriptive text |
| `table2_post_quantum_cryptography.csv` | 7 | Table 2 | Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330, Table 2 | Bytes and algorithm descriptions within text |
| `table3_semantic_sovereignty_breaks.csv` | 4 | Table 3 | Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330, Table 3 | Descriptive text with reported empirical values |
| `table4_eu_regulatory_compliance.csv` | 5 | Table 4 | Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330, Table 4 | Calendar dates and descriptive text |
| `table5_operational_action_agenda.csv` | 7 | Table 5 | Mamun (2026), Sovereign Statecraft in the Neural Age, https://doi.org/10.5281/zenodo.25755330, Table 5 | Calendar-year phases; descriptive instruments and milestones |

## Notes

- `fig02_sovereign_technology_stack.csv`: Transcribed from the diagram image and the paper's description of the Triple-Lock; this graphic contains no numeric data arrays. Overall frame: Managed Interdependence (2027–2035).
- `fig04_gpu_financing.csv`: Closed through December 2026; headline commitments including undrawn credit.
- `fig04_gpu_rental_rates.csv`: December 2026; pre-GST and pre-40% subsidy.
- `fig05_silicon_concentration.csv`: For >60% and >90%, the plotted values are the reported thresholds; only lower bounds are reported.
- `fig06_cooling_electricity.csv`: Modelled steady state for a 10 MW IT factory.
- `fig06_energy_indicators.csv`: Transcribed from the indicator cards in interactive/03.html.
- `fig06_lng_cost_sensitivity.csv`: Marginal annual imported LNG fuel cost, assuming a 7.0 MMBtu/MWh combined-cycle gas turbine.
- `fig07_pqc_artifact_sizes.csv`: ECDSA is approximately 64 bytes, as shown in Table 2.
- `fig08_agent_reliability.csv`: Model: P(success) = (1 − e)^n × 100.
- `fig08_runtime_latency.csv`: Approximate values transcribed from the annotation in interactive/04.html.
- `fig09_bangla_tokenisation.csv`: subchar_pct retains the original embedded field name; the graphic does not display a separate label or definition for that field.
- `fig10_funding_gap.csv`: Combines actual funding, targets, a heritage benchmark and cumulative private debt, as labelled.
- `fig11_eu_trade_timeline.csv`: The figure also shades 2027–2029 as the critical sovereign traceability and preparation window.
- `fig12_garment_automation.csv`: Process-level simulation of a 1,500-worker ready-made garment factory.
- `fig12_trade_indicators.csv`: Transcribed from the indicator cards in interactive/06.html.
- `fig13_synthesis_connections.csv`: Arrows drawn in the illustrative schematic.
- `fig13_synthesis_roadmap.csv`: Illustrative architectural schematic.

## Rebuild

From the repository root (Python 3 and Node.js):

```bash
python3 data/build_datasets.py
```

The script reads interactive/*.html, the plotting scripts in source/, and the tables in source_text/paper_source.md.

Licence: CC BY 4.0. Cite the paper and retain attribution to the underlying sources.
