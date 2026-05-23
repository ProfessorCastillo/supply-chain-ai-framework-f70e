# Research Plan

## Motivation & Novelty Assessment

### Why This Research Matters
LLMs and agentic systems are entering supply chain management as interfaces, planners, negotiators, and operational decision makers. Empirical SCM methods built around human respondents, archival records, lab subjects, and conventional simulations need revision when the behavioral unit is a prompted model whose actions depend on prompt wording, context, model version, memory, and deployment protocol.

### Gap in Existing Work
The gathered literature shows strong work on LLM-enabled optimization (OptiGuide), LLM inventory agents (InvAgent), machine/agent behavior, social simulations, and robustness audits. What remains underdeveloped is an SCM-specific framework that tells researchers when AI is the tool, proxy, decision maker, or subject; how to map designs across GSCF process domains; and how to report validity threats unique to prompted systems.

### Our Novel Contribution
This project contributes a framework for empirical SCM research in the prompt age, organized around the GSCF eight-process model and four agent-native research designs: behavioral audits, agentic simulation, LLM-as-proxy designs, and longitudinal observation of deployed systems. It also produces a small real-model behavioral audit to empirically demonstrate why prompt-subject SCM research needs robustness checks and reporting standards.

### Experiment Justification
- Experiment 1: Behavioral audit of GPT-4.1 inventory ordering decisions. This demonstrates how an LLM can be treated as an empirical SCM subject with observable actions, rationales, confidence, and operational regret.
- Experiment 2: Prompt-variant robustness audit. This tests whether decision behavior changes under semantically related prompt frames, directly motivating validity threats and reporting standards for prompted systems.
- Experiment 3: GSCF mapping and design taxonomy synthesis. This converts empirical findings and literature evidence into a multi-level methodological framework for SCM researchers.

## Research Question
How should empirical SCM research be reconceptualized when the behavioral unit of analysis may be a prompted LLM or agentic AI system rather than a human manager, and what validity/reporting standards are required for such studies?

## Background and Motivation
Canonical SCM empirical traditions assume relatively stable human respondents, passive analytical tools, or simulation rules specified by researchers. In agentic SCM settings, LLMs can be decision subjects whose behavior emerges from prompts, model weights, context windows, memory, tool access, and deployment environments. This creates a methodological gap: SCM researchers need designs that can observe, intervene on, audit, and report AI behavior as empirical data.

## Hypothesis Decomposition
- H1: Prompted LLMs produce measurable SCM decision behavior that can be evaluated against operational baselines.
- H2: LLM-subject behavior varies across prompt frames even when the underlying inventory task is held constant.
- H3: Existing SCM design categories are insufficient without explicit treatment of model version, prompt, context, interaction protocol, and deployment traceability.
- H4: A GSCF-organized taxonomy can clarify which agent-native design is appropriate for each SCM process domain.

Independent variables are prompt condition, scenario characteristics, and baseline policy. Dependent variables are order quantity, JSON validity, confidence, absolute deviation from the cost-minimizing heuristic, expected cost, regret, and qualitative error class.

## Proposed Methodology

### Approach
Use a mixed conceptual-empirical design. First, synthesize the gathered literature into a framework. Second, run a small real-model behavioral audit on Walmart inventory scenarios to instantiate the framework with empirical evidence. Third, analyze decision robustness and use the results to derive reporting standards.

### Experimental Steps
1. Load and validate `datasets/walmart_inventory_2024`; stratify sample scenarios by inventory pressure.
2. Construct decision tasks with observable operational variables: inventory, recent units sold, price, lead time, capacity, holding cost, and stockout penalty.
3. Compute transparent baselines: no-order, tracking-demand, base-stock, and a bootstrap cost-minimizing order.
4. Query GPT-4.1 under three prompt conditions: direct manager prompt, GSCF/context-navigation prompt, and cash-constrained perturbation.
5. Parse JSON outputs, score operational cost/regret, and classify validity-relevant failure modes.
6. Run paired statistical comparisons across prompt conditions and generate tables/figures.
7. Synthesize taxonomy, validity typology, reporting standards, and GSCF research agenda.

### Baselines
No-order establishes a naive lower bound. Tracking-demand and base-stock mirror standard inventory heuristics noted in InvAgent-style research. The bootstrap cost-minimizing order is the normative comparison for expected holding/stockout cost under each scenario.

### Evaluation Metrics
Primary metrics: expected cost, regret versus cost-minimizing order, absolute order deviation, service-rate proxy, and parse validity. Secondary metrics: confidence, rationale/error categories, and prompt-condition sensitivity.

### Statistical Analysis Plan
Use paired nonparametric Wilcoxon signed-rank tests for regret differences between prompt conditions because each scenario is evaluated repeatedly and regret distributions may be skewed. Report means, medians, confidence intervals via bootstrap, and effect sizes using paired mean differences. Significance threshold is 0.05, with interpretation focused on practical as well as statistical magnitude.

## Expected Outcomes
Evidence supporting the hypothesis would show that GPT-4.1 decisions are measurable but prompt-sensitive, sometimes diverging from operational baselines in ways that matter for cost and validity. Evidence against the hypothesis would show stable, baseline-equivalent decisions across prompts with no special reporting needs beyond ordinary SCM experiment protocols.

## Timeline and Milestones
- Environment/resource validation: completed at session start.
- Planning and dataset inspection: 20 minutes.
- Experiment harness implementation: 60 minutes.
- API execution and analysis: 60 minutes.
- Report, PDF, and README generation: 45 minutes.

## Potential Challenges
API failures will be handled with retries and cached outputs. Invalid JSON will be repaired when possible and otherwise scored as invalid. Dataset limitations are mitigated by using the experiment as a behavioral audit demonstration rather than a definitive inventory-optimization benchmark.

## Success Criteria
The session succeeds if it produces reproducible code, cached real-model outputs, statistical results, figures, `REPORT.md`, a PDF report, and `README.md`, with all claims tied either to empirical results or the gathered literature.
