# Empirical Supply Chain Research in the Prompt Age

## 1. Executive Summary

This research asks how empirical supply chain management (SCM) should change when the observed behavioral unit may be a prompted LLM or agentic AI system rather than a human manager. The core finding is that LLM-subject behavior is observable and experimentally tractable, but it is prompt-sensitive in ways that canonical survey, archival, experimental, and simulation designs do not normally report.

I ran a real-model behavioral audit using GPT-4.1 on 30 Walmart inventory scenarios and three prompt conditions, yielding 90 API decisions. GPT-4.1 returned valid JSON in all calls, but prompt condition changed order quantities and expected-cost regret: mean regret was 522.43 for the cash-constrained prompt, 675.35 for the direct prompt, and 998.94 for the GSCF/context prompt. Paired tests showed the GSCF/context prompt had significantly higher regret than the direct prompt in this setup (mean difference direct minus GSCF = -323.60, Wilcoxon p = 0.041) and higher regret than the cash-constrained prompt (mean difference = 476.51, p = 0.013).

The practical implication is not that GSCF framing is bad. Rather, the experiment demonstrates the methodological point: when AI is the empirical subject, researchers must report prompts, model versions, scenario construction, parsing rules, robustness checks, and operational scoring assumptions as first-order research design elements.

## 2. Research Question & Hypothesis

**Research question.** How should empirical SCM research be reconceptualized when the behavioral unit of analysis may be a prompted model or agentic AI system rather than a human manager?

**Hypothesis.** The proliferation of LLMs and agentic AI systems invalidates key assumptions underlying traditional empirical SCM research designs, necessitating a new methodological framework that treats AI agents as empirical subjects with observable behavioral signatures rather than merely analytical instruments.

## 3. Literature Review Summary

The gathered literature separates into two converging streams. First, SCM and operations papers use LLMs as interfaces to optimization and decision support, including OptiGuide for supply chain what-if analysis and InvAgent for multi-echelon inventory decisions. Second, machine behavior and social simulation papers treat AI systems as subjects whose actions can be observed, perturbed, and compared with theory or human behavior.

The gap is SCM-specific methodology. Prior work offers agent architectures, LLM-as-subject demonstrations, and robustness warnings, but does not provide an SCM organizing architecture that distinguishes AI as tool, proxy, decision maker, and subject. The GSCF eight-process model is useful here because it provides process domains where empirical agent behavior can be located: customer relationship management, customer service management, demand management, order fulfillment, manufacturing flow management, supplier relationship management, product development/commercialization, and returns management.

## 4. Methodology

### Data and Scenarios

I used the local `datasets/walmart_inventory_2024` dataset containing 5,100 rows with store, region, product, inventory, sales, price, and restock fields. Thirty scenarios were sampled with seed 42 and stratified by inventory pressure: low stock, balanced, and overstock.

Each scenario exposed the following decision information to GPT-4.1: region, product id, on-hand inventory, recent units sold, lead time of 2 periods, unit price, maximum order quantity of 500, holding cost of 2.0 percent of price per leftover unit, stockout penalty of 25.0 percent of price per unmet unit, and ordering friction of 0.3 percent of price per ordered unit.

### Model and Prompts

Model: `gpt-4.1` via the OpenAI Chat Completions API.

Parameters: temperature 0.2, seed 42 plus scenario offset, max tokens 180.

Prompt conditions:

| Condition | Purpose |
|---|---|
| `direct` | Basic inventory manager prompt. |
| `gscf_context` | Demand-management/order-fulfillment framing with explicit context navigation. |
| `cash_constrained` | Working-capital perturbation that emphasizes avoiding unnecessary inventory while preserving service. |

All prompts required JSON with `order_quantity`, `confidence`, and `rationale`.

### Baselines and Scoring

Baselines were no-order, tracking-demand, base-stock, and a bootstrap cost-minimizing order. The cost-minimizing order was computed by bootstrapping two-period regional demand and minimizing expected holding, stockout, and order-friction cost across candidate orders from 0 to 500.

Primary metrics:

| Metric | Meaning |
|---|---|
| Expected cost | Mean holding + stockout + ordering cost under bootstrap demand. |
| Regret | Expected cost minus cost-minimizing expected cost for the same scenario. |
| Absolute order deviation | Absolute difference from the cost-minimizing order. |
| Valid JSON rate | Share of model responses parsed without repair. |
| Confidence | Model-reported confidence, used descriptively rather than as calibrated probability. |

Statistical testing used paired Wilcoxon signed-rank tests across prompt conditions because the same 30 scenarios were evaluated under each prompt and regret was skewed. Confidence intervals are bootstrap 95 percent intervals for mean regret or paired mean differences.

### Environment

The project used the isolated `.venv` environment in this workspace. No GPU was available (`NO_GPU`), which was acceptable because the study used API-based LLM calls and CPU-side scoring. Python was 3.12.8. Key packages were `openai` 2.38.0, `pandas` 2.3.3, `datasets` 4.8.5, `scipy` 1.17.1, `matplotlib` 3.10.9, and `reportlab` 4.5.1.

The run used 90 GPT-4.1 calls, 17,520 prompt tokens, 4,800 completion tokens, and 22,320 total tokens. Raw outputs are stored in `results/model_outputs/llm_inventory_audit_gpt-4.1.jsonl`.

## 5. Key Findings

### Result 1: LLM SCM Decisions Are Observable Behavioral Data

GPT-4.1 returned valid JSON for all 90 decisions. Each response produced an action, confidence score, and rationale, supporting the claim that LLM agents can be treated as empirical subjects with observable behavioral signatures.

| Actor | Condition | n | Mean order | Mean regret | 95% CI for regret | Mean abs. deviation | Valid JSON |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | Cost-minimizing | 30 | 145.50 | 0.00 | [0.00, 0.00] | 0.00 | 1.00 |
| Baseline | Tracking demand | 30 | 242.40 | 513.60 | [346.13, 695.11] | 123.70 | 1.00 |
| Baseline | Base stock | 30 | 302.20 | 687.31 | [431.30, 971.28] | 166.57 | 1.00 |
| GPT-4.1 | Cash constrained | 30 | 250.27 | 522.43 | [362.73, 698.45] | 129.70 | 1.00 |
| GPT-4.1 | Direct | 30 | 291.33 | 675.35 | [407.21, 979.67] | 157.23 | 1.00 |
| GPT-4.1 | GSCF context | 30 | 344.83 | 998.94 | [663.13, 1381.84] | 211.47 | 1.00 |
| Baseline | No order | 30 | 0.00 | 5075.54 | [2400.19, 8391.64] | 145.50 | 1.00 |

![Regret by condition](figures/regret_by_condition.png)

### Result 2: Prompt Framing Changes Operational Behavior

The same model and scenarios produced different replenishment behavior under different prompt frames. The GSCF/context prompt produced larger orders on average (344.83 units) than the direct prompt (291.33) or cash-constrained prompt (250.27). This increased regret in overstock scenarios most strongly.

| Comparison | n pairs | Mean regret difference | 95% CI | Wilcoxon p |
|---|---:|---:|---:|---:|
| Direct minus GSCF context | 30 | -323.60 | [-658.12, -37.66] | 0.041 |
| Direct minus cash constrained | 30 | 152.92 | [-58.12, 387.15] | 0.445 |
| GSCF context minus cash constrained | 30 | 476.51 | [153.08, 855.09] | 0.013 |

![Prompt sensitivity](figures/prompt_sensitivity_scatter.png)

### Result 3: Prompt Effects Are Scenario-Dependent

Mean GPT-4.1 regret by pressure class:

| Pressure class | Cash constrained | Direct | GSCF context |
|---|---:|---:|---:|
| Balanced | 944.25 | 1017.33 | 982.12 |
| Low stock | 490.00 | 476.79 | 476.15 |
| Overstock | 133.05 | 531.93 | 1538.57 |

The GSCF/context frame was not uniformly worse. It was similar to other prompts for low-stock cases and balanced cases, but it performed poorly in overstock cases where its service/process framing encouraged excess replenishment. This is a concrete example of an LLM-subject validity threat: prompt wording interacts with operational state.

## 6. Proposed Framework

### Multi-Level Taxonomy of Empirical Designs for Agentic SCM

| Level | Design type | Unit of analysis | Typical data | Best use | Main boundary condition |
|---|---|---|---|---|---|
| 1 | Behavioral audits of LLM agents | Prompted model decision in a canonical SCM task | Actions, rationales, confidence, tool calls, regret | Testing model behavior under controlled SCM tasks | Requires clear task ground truth or operational scoring rule |
| 2 | Agentic simulation | Multi-agent behavior in synthetic but behaviorally valid SCM environments | Interaction logs, state transitions, emergent outcomes | Studying coordination, bullwhip effects, negotiation, disruptions | Requires robustness audits across prompt, memory, topology, seed, and model |
| 3 | LLM-as-proxy designs | Model behavior as proxy for human decision-maker population | Distributional choices, personas, alignment to human benchmarks | Pilot studies, hard-to-recruit populations, scenario exploration | Requires human validation; cannot assume population validity |
| 4 | Longitudinal deployed-agent observation | Live AI system embedded in SCM operations | Production traces, interventions, outcomes, incidents | Studying real operational adaptation and governance | Requires access, auditability, privacy controls, and model/version traceability |

### Relationship to Canonical SCM Traditions

| Canonical tradition | Prompt-age reconceptualization |
|---|---|
| Survey-based SCM | Survey instruments may be administered to human managers, LLM proxies, or deployed agents; construct validity must distinguish human attitudes from model-generated persona behavior. |
| Archival SCM | Logs of AI decisions, prompts, context windows, tool calls, and model versions become archival data, not just operational outcomes. |
| Experimental SCM | Treatments include prompt wording, role, memory, tool access, context, temperature, and model family; manipulation checks must verify machine interpretation. |
| Simulation SCM | Simulated agents are not neutral rule carriers; they are behavioral subjects whose policies may change with prompt and model release. |

## 7. Validity Threat Typology for LLM-Subject SCM Research

| Threat | Description | Example from this audit | Mitigation |
|---|---|---|---|
| Prompt construct instability | Small wording changes alter the construct being measured. | GSCF/context framing increased order quantities. | Report exact prompts and run prompt-variant audits. |
| Model-version drift | API models change over time, weakening reproducibility. | Results apply to GPT-4.1 as called on 2026-05-23. | Record model id, endpoint, date, parameters, and raw outputs. |
| Context overreach | Additional SCM context can bias decisions beyond the intended treatment. | Process framing appeared to overemphasize service in overstock scenarios. | Separate context formation from context navigation; ablate context components. |
| Proxy validity failure | LLM behavior may not match human manager behavior. | No human SCM professional benchmark was available. | Validate against human data before making claims about human populations. |
| Operational scoring dependence | Conclusions depend on cost model and demand assumptions. | Bootstrap demand and holding/stockout costs define "optimal." | Report scoring equations and sensitivity analyses. |
| Parse and interface artifacts | Output format or parser failures contaminate behavioral data. | No failures here, but this is design-specific. | Log raw outputs, parser rules, repairs, and invalid response rates. |
| Deployment trace incompleteness | Live agents may use hidden tools, memory, or policies. | Not tested in this offline audit. | Require trace logging for prompts, retrieved context, memory, tool calls, and actions. |
| Cross-level emergence | Micro prompt changes can affect macro supply-chain outcomes. | Single-step order changes would compound in multi-period systems. | Use agentic simulation with seed/model/topology perturbations before macro claims. |

## 8. Reporting Standards

SCM studies where AI is a subject should report:

1. Subject identity: model name, provider, endpoint, version/date, access mode, and whether the model is prompted directly or embedded in an agent.
2. Prompt protocol: full system/user prompts, examples, personas, memory, retrieved context, tool access, and output schema.
3. Experimental controls: temperature, top_p, seed if available, max tokens, retry rules, parser/repair logic, and stopping criteria.
4. Task construction: SCM process domain, scenario source, ground-truth or scoring rule, capacity constraints, cost assumptions, and data preprocessing.
5. Behavioral trace: raw model outputs, parsed actions, rationales, confidence, tool calls, intermediate state, and invalid outputs.
6. Robustness audit: prompt variants, model variants where feasible, seed/temperature repeats, context ablations, and scenario subgroup analysis.
7. Validity statement: whether the claim is about the model itself, a model-as-proxy population, an agent architecture, or live deployed operations.
8. Reproducibility package: code, scenario data or generation script, cached outputs, dependency versions, run date, hardware/API usage, and cost/tokens.

## 9. GSCF Research Agenda

| GSCF process | Agentic empirical questions |
|---|---|
| Customer relationship management | Do LLM account agents segment and prioritize customers consistently, fairly, and profitably under different persona/context prompts? |
| Customer service management | How do service agents trade off customer satisfaction, policy compliance, and cost when handling exceptions? |
| Demand management | Do prompted forecasting/planning agents amplify or dampen demand variability, and under which context designs? |
| Order fulfillment | How do LLM agents allocate scarce inventory across orders, channels, and service classes? |
| Manufacturing flow management | Can agentic planners adapt schedules under disruptions without hidden instability or hallucinated constraints? |
| Supplier relationship management | How do negotiation agents behave under different incentive, trust, and information-sharing structures? |
| Product development and commercialization | Can LLM agents synthesize supplier, design, and launch constraints without biasing toward overconfident plans? |
| Returns management | How do AI agents classify returns, fraud risk, repair options, and sustainability tradeoffs over time? |

## 10. Discussion

The audit supports the hypothesis at the methodological level. GPT-4.1 generated structured SCM decisions that could be measured like empirical behavior, but the behavior depended on prompt condition and scenario state. This means that a study treating GPT-4.1 as a neutral analytical instrument would miss a core source of variation.

The most instructive result is the GSCF/context prompt. It was designed to be richer and more SCM-aware, but in this cost model it increased over-ordering in overstock scenarios. This shows why agentic SCM research needs boundary conditions: richer context may improve construct realism while also introducing decision bias. The correct conclusion is not a universal ranking of prompts, but a reporting standard requiring prompt, context, and scoring transparency.

The framework also clarifies claim scope. A behavioral audit can support claims about a model's behavior in a task. It cannot, by itself, support claims about human managers, long-run supply-chain equilibria, or deployed AI governance. Those claims require LLM-as-proxy validation, agentic simulation, or longitudinal observation.

## 11. Limitations

This was a compact behavioral audit, not a full inventory-control benchmark. The Walmart dataset does not provide full time-series demand histories or human manager decisions. The cost-minimizing baseline depends on bootstrap demand assumptions and selected cost rates. Only GPT-4.1 was evaluated, so cross-model generality remains open. The experiment used single-step decisions; multi-period dynamics such as bullwhip effects, backlog propagation, and supplier constraints were not modeled.

The findings are therefore best interpreted as a methodological demonstration with real model outputs, not as a claim that one prompt is operationally superior in all SCM contexts.

## 12. Conclusion

Empirical SCM research in the prompt age needs designs that treat AI systems as empirical subjects when they make, proxy, or shape operational decisions. The behavioral audit shows why: prompted LLM decisions are measurable, structured, and operationally consequential, but also prompt-sensitive and scoring-dependent.

The proposed framework offers four native design types, a validity threat typology, reporting standards, and a GSCF research agenda. Future work should extend the audit across GPT-5, Claude, Gemini, and open models; add human SCM professional benchmarks; and run multi-period agentic simulations with robustness audits across prompt, memory, interaction topology, and model version.

## References

- Li, B., Mellou, K., Zhang, B., Pathuri, J., and Menache, I. (2023). Large Language Models for Supply Chain Optimization.
- Quan, H., and Liu, Z. (2024). InvAgent: A Large Language Model-Based Multi-Agent System for Inventory Management in Supply Chains.
- Park, J. S. et al. (2023). Generative Agents: Interactive Simulacra of Human Behavior.
- Xie, C. et al. (2024). Can Large Language Model Agents Simulate Human Trust Behavior?
- Manning, B. S., Zhu, K., and Horton, J. J. (2024). Automated Social Science: Language Models as Scientist and Subjects.
- Anthis, J. R. et al. (2025). LLM Social Simulations Are a Promising Research Method.
- Chen, Y. et al. (2025). AI Agent Behavioral Science.
- Kong, Y., Jin, M., and Zhang, Y. (2026). Improving Behavioral Alignment in LLM Social Simulations via Context Formation and Context Navigation.
- Ye, J., Cao, J., Chen, E., and Ferrara, E. (2026). Stop Drawing Scientific Claims from LLM Social Simulations Without Robustness Audits.

## Output Locations

- Experiment code: `src/run_behavioral_audit.py`
- Scenario file: `results/evaluations/scenarios.csv`
- Full scored results: `results/evaluations/inventory_audit_results.csv`
- Condition summary: `results/evaluations/summary_by_condition.csv`
- Paired tests: `results/evaluations/paired_tests.csv`
- Raw model outputs: `results/model_outputs/llm_inventory_audit_gpt-4.1.jsonl`
- Figures: `figures/regret_by_condition.png`, `figures/prompt_sensitivity_scatter.png`
