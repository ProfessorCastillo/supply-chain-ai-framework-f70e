# Resources Catalog

## Summary

Resources were gathered for the project "Empirical Supply Chain Research in the Prompt Age: A New Framework for an Agentic Research Environment." The emphasis is on resources that support experiments where LLM/agentic systems are empirical SCM decision subjects with observable behavioral signatures.

## Papers

Total papers downloaded: 12

| Title | Authors | Year | File | Key Info |
|---|---|---:|---|---|
| Large Language Models for Supply Chain Optimization | Li et al. | 2023 | `papers/2307.03875_large_language_models_for_supply_chain_optimization.pdf` | OptiGuide and SCM what-if benchmark |
| InvAgent | Quan and Liu | 2024 | `papers/2407.11384_invagent_a_large_language_model_based_multi_agent_system_for_inventory.pdf` | LLM inventory agents |
| Large Language Models for Supply Chain Decisions | Simchi-Levi et al. | 2025 | `papers/2507.21502_large_language_models_for_supply_chain_decisions.pdf` | SCM decision support chapter |
| Integrating LLMs with Network Optimization | Venkatachalam | 2025 | `papers/2508.21622_integrating_large_language_models_with_network_optimization_for_intera.pdf` | Agent/API planning architecture |
| LLMs in Operations Research | Wang and Li | 2025 | `papers/2509.18180_large_language_models_in_operations_research_methods_applications_and_.pdf` | OR survey |
| Generative Agents | Park et al. | 2023 | `papers/2304.03442_generative_agents_interactive_simulacra_of_human_behavior.pdf` | Memory, reflection, planning |
| Can LLM Agents Simulate Human Trust Behavior? | Xie et al. | 2024 | `papers/2402.04559_can_large_language_model_agents_simulate_human_trust_behavior.pdf` | Trust Game alignment |
| Automated Social Science | Manning et al. | 2024 | `papers/2404.11794_automated_social_science_language_models_as_scientist_and_subjects.pdf` | LLMs as scientist and subjects |
| LLM Social Simulations Are a Promising Research Method | Anthis et al. | 2025 | `papers/2504.02234_llm_social_simulations_are_a_promising_research_method.pdf` | Simulation-method position |
| AI Agent Behavioral Science | Chen et al. | 2025 | `papers/2506.06366_ai_agent_behavioral_science.pdf` | Behavioral-science paradigm |
| Improving Behavioral Alignment | Kong et al. | 2026 | `papers/2601.01546_improving_behavioral_alignment_in_llm_social_simulations_via_context_f.pdf` | Context formation/navigation |
| Robustness Audits for LLM Social Simulations | Ye et al. | 2026 | `papers/2605.18890_stop_drawing_scientific_claims_from_llm_social_simulations_without_rob.pdf` | TRAILS audit framework |

See `papers/README.md` for detailed descriptions.

## Datasets

Total datasets downloaded: 3

| Name | Source | Size | Task | Location | Notes |
|---|---|---:|---|---|---|
| SupplyChainDataset | Hugging Face `alalfi/SupplyChainDataset` | 180,519 rows | Operations analysis | `datasets/alalfi_supply_chain_dataset/` | Delivery risk, orders, shipment timing |
| Supply Chain Q&A | Hugging Face `sebdg/supply_chain_q_a` | 1,339 rows | Prompt QA | `datasets/sebdg_supply_chain_q_a/` | SCM instruction following |
| Walmart Inventory 2024 | Hugging Face `Johnygiya/Walmart_inventory_2024` | 5,100 rows | Inventory decisions | `datasets/walmart_inventory_2024/` | Store/product inventory and sales fields |

See `datasets/README.md` for download and loading instructions.

## Code Repositories

Total repositories cloned: 5

| Name | URL | Purpose | Location | Notes |
|---|---|---|---|---|
| InvAgent | https://github.com/zefang-liu/InvAgent | LLM inventory agent baseline | `code/InvAgent/` | Requires API key for AutoGen runs |
| OptiGuide | https://github.com/microsoft/OptiGuide | SCM what-if optimization benchmark | `code/OptiGuide/` | Full runs may require Gurobi |
| generative_agents | https://github.com/joonspk-research/generative_agents | Agent memory/reflection/planning architecture | `code/generative_agents/` | Legacy Python/Django stack |
| butterfly-effect-sim | https://github.com/angelayejinyi/butterfly-effect-sim | Robustness-audit simulations | `code/butterfly-effect-sim/` | Compact artifact, some large inputs absent |
| lm-automated-social-science | https://github.com/KeHang-Zhu/lm-automated-social-science | LLM scientist/subject SCM experiments | `code/lm-automated-social-science/` | Requires OpenAI and R/lavaan for full workflow |

See `code/README.md` for detailed descriptions.

## Resource Gathering Notes

### Search Strategy

The paper-finder service was attempted first and reported unavailable. Manual fallback search used arXiv, web search, Hugging Face dataset search, and GitHub search. Search terms included combinations of large language models, agentic AI, supply chain management, inventory management, social simulation, LLM subjects, behavioral alignment, and robustness audits.

### Selection Criteria

Resources were selected when they directly supported one of three needs:

- SCM decision environments where agents can act.
- Methodological literature treating LLM agents as empirical subjects.
- Code or datasets that can support repeatable experiments and robustness audits.

### Challenges Encountered

- Some papers are conceptual or survey-oriented and do not include code.
- Full reproduction of OptiGuide may require Gurobi licensing.
- Generative Agents uses older dependencies and a large environment asset tree.
- `butterfly-effect-sim` upstream is a compact artifact and does not include all large generated outputs or input folders referenced in the README.
- Dataset licenses were not always explicit in Hugging Face metadata.

### Gaps and Workarounds

- No high-quality public human benchmark dataset for SCM professional decision behavior was found. Workaround: use operational datasets plus rule-based, solver-based, and literature-derived baselines.
- Human-agent SCM negotiation data remains sparse. Workaround: adapt Automated Social Science and Trust Game style methods to procurement or wholesale-price scenarios.
- Some datasets contain personal or quasi-personal fields. Workaround: drop identifiers and retain only operational variables.

## Recommendations for Experiment Design

1. Primary datasets: Start with `walmart_inventory_2024` for rapid inventory-decision experiments, then use `alalfi_supply_chain_dataset` for richer operational context.
2. Baseline methods: Use base-stock and tracking-demand policies from InvAgent, solver ground truth from OptiGuide where possible, and direct LLM elicitation as a weak baseline.
3. Evaluation metrics: Measure cost/profit, stockouts, service level, solver correctness, behavioral alignment, and robustness under prompt/model/seed/context perturbations.
4. Code to adapt: Use InvAgent for inventory-control mechanics, OptiGuide for what-if solver-grounded tasks, lm-automated-social-science for SCM causal experimental structure, and butterfly-effect-sim for robustness-audit design.

## Research Execution Notes

The completed execution used `walmart_inventory_2024` for a real-model behavioral audit of GPT-4.1 as an SCM decision subject. Thirty inventory scenarios were sampled with seed 42 and evaluated under three prompt conditions (`direct`, `gscf_context`, and `cash_constrained`) for 90 total model calls. Baselines included no-order, tracking-demand, base-stock, and a bootstrap cost-minimizing order.

Generated outputs:

- `planning.md`: motivation, novelty, and preregistered design.
- `src/run_behavioral_audit.py`: experiment implementation and analysis.
- `results/model_outputs/llm_inventory_audit_gpt-4.1.jsonl`: cached raw model outputs.
- `results/evaluations/inventory_audit_results.csv`: full scored results.
- `results/evaluations/summary_by_condition.csv`: condition-level summary.
- `results/evaluations/paired_tests.csv`: paired Wilcoxon tests.
- `figures/regret_by_condition.png` and `figures/prompt_sensitivity_scatter.png`: visualizations.
- `REPORT.md` and `REPORT.pdf`: final research report and required PDF output.
