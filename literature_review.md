# Literature Review

## Research Area Overview

The literature now separates into two converging streams. The first uses LLMs to explain, modify, or automate supply-chain and operations-research decisions. The second treats LLM agents as behavioral subjects whose actions can be observed, intervened on, and compared with human behavior. The research hypothesis is well supported as a methodological problem: once agentic AI systems become decision makers, confederates, or simulated subjects inside SCM workflows, empirical SCM designs can no longer assume stable human-only cognition, fixed treatment delivery, or passive analytical tooling.

## Key Papers

### Large Language Models for Supply Chain Optimization
- Authors: Li, Mellou, Zhang, Pathuri, Menache
- Year: 2023
- Source: arXiv:2307.03875
- Key contribution: OptiGuide, an LLM plus solver framework for natural-language what-if analysis over optimization outputs.
- Methodology: Multi-agent LLM workflow with coder, safeguard, interpreter, solver, database, and application documents.
- Datasets used: Five benchmark scenarios: facility location, multi-commodity network flow, workforce assignment, TSP, and coffee distribution.
- Results: Reports 93 percent average accuracy with GPT-4 across scenarios using metrics for accuracy, within-scenario generalization, and extrapolation.
- Code available: Yes, `code/OptiGuide/`.
- Relevance: Provides an SCM benchmark where LLM behavior can be evaluated as part of the empirical object, not only as analysis support.

### InvAgent
- Authors: Quan and Liu
- Year: 2024
- Source: arXiv:2407.11384
- Key contribution: LLM agents make zero-shot inventory decisions in a multi-echelon supply chain.
- Methodology: Four-stage inventory environment with lead times, demand scenarios, and LLM decision prompts.
- Datasets used: Simulated constant, variable, larger variable, seasonal, and normal demand scenarios.
- Baselines: Base-stock policy, tracking-demand policy, IPPO, MAPPO.
- Results: RL methods can win in some settings after training, but InvAgent is easier to implement, stable, explainable, and competitive without prior training.
- Code available: Yes, `code/InvAgent/`.
- Relevance: Direct model for SCM experiments where AI agents are decision subjects.

### Automated Social Science
- Authors: Manning, Zhu, Horton
- Year: 2024
- Source: arXiv:2404.11794 / NBER w32381
- Key contribution: LLMs generate hypotheses and structural causal models, then act as subjects in in silico experiments.
- Methodology: SCMs define hypotheses, agent construction, experimental design, and analysis plan.
- Scenarios: Negotiation, bail hearing, job interview, and auction.
- Results: Direct elicitation from the LLM is weaker than running simulations and fitting the resulting SCM; auction simulations align with auction theory better than elicited price predictions.
- Code available: Yes, `code/lm-automated-social-science/`.
- Relevance: Strong template for turning SCM research questions into agent-subject experiments with causal structure.

### Generative Agents
- Authors: Park et al.
- Year: 2023
- Source: arXiv:2304.03442
- Key contribution: Memory, reflection, and planning architecture for believable agent behavior.
- Methodology: Sandbox environment with 25 agents and human evaluation of believability; ablations test memory, reflection, and planning components.
- Results: Agents display individual and emergent social behaviors, but runs were costly and sensitive to model limitations.
- Code available: Yes, `code/generative_agents/`.
- Relevance: Supplies architectural patterns for agent memory, behavioral traces, and interaction logs.

### Can LLM Agents Simulate Human Trust Behavior?
- Authors: Xie et al.
- Year: 2024
- Source: arXiv:2402.04559
- Key contribution: Tests whether LLM agents reproduce human trust-game behavior.
- Methodology: Trust Game simulations and comparisons with human behavioral economics studies.
- Results: GPT-4 agents show comparatively high behavioral alignment; smaller or weaker models align less reliably.
- Code available: Project site listed in paper; not cloned.
- Relevance: Demonstrates that behavioral alignment is empirical and model-dependent.

### LLM Social Simulations Are a Promising Research Method
- Authors: Anthis et al.
- Year: 2025
- Source: arXiv:2504.02234
- Key contribution: Position paper reviewing LLM simulations as human-subject proxies.
- Methodology: Synthesis of empirical comparisons and methodological commentaries.
- Results: Identifies five challenges: diversity, bias, sycophancy, alienness, and generalization.
- Code available: Not applicable.
- Relevance: Good framing for when LLM subjects may support pilot or exploratory SCM studies.

### AI Agent Behavioral Science
- Authors: Chen et al.
- Year: 2025
- Source: arXiv:2506.06366
- Key contribution: Calls for systematic observation, intervention, and theory-guided interpretation of AI agent behavior.
- Methodology: Survey across individual agents, multi-agent settings, and human-agent interaction.
- Results: Highlights limits of current benchmarks, black-box behavior, and scenario diversity.
- Code available: Not applicable.
- Relevance: Closest conceptual match to "observable behavioral signatures."

### Improving Behavioral Alignment in LLM Social Simulations
- Authors: Kong, Jin, Zhang
- Year: 2026
- Source: arXiv:2601.01546
- Key contribution: Two-stage prompt framework: context formation and context navigation.
- Methodology: Replications of sequential purchasing, crowdfunding, and demand-estimation tasks across GPT-4o, GPT-5, Claude Sonnet, and DeepSeek-R1.
- Results: Complex decision settings require both accurate context and guided navigation; simpler tasks may only require context formation.
- Code available: Not found during search.
- Relevance: Strong design guidance for SCM agent experiments where beliefs, anticipation, and information context matter.

### Stop Drawing Scientific Claims from LLM Social Simulations Without Robustness Audits
- Authors: Ye, Cao, Chen, Ferrara
- Year: 2026
- Source: arXiv:2605.18890
- Key contribution: TRAILS taxonomy for robustness audits across agent, interaction, and system levels.
- Methodology: Repeated Prisoner's Dilemma and social-media echo-chamber case studies with perturbation analysis.
- Results: Small design changes can cause large macro-outcome shifts; robustness must be measured per claim and per model.
- Code available: Yes, `code/butterfly-effect-sim/`.
- Relevance: Essential for validating any SCM claim drawn from agent simulations.

## Common Methodologies

- LLM as interface to optimizer: OptiGuide and later SCM decision work use LLMs to translate natural language into solver queries, explanations, and model updates.
- LLM as autonomous decision subject: InvAgent, trust-game simulations, and behavioral-alignment papers place agents inside decision environments and observe actions.
- LLM as scientist and subject: Automated Social Science uses LLMs to generate SCMs and then instantiate subjects for simulation.
- Agent-based simulation with memory: Generative Agents provides memory stream, retrieval, reflection, and planning mechanisms.
- Robustness audit: Recent work treats prompt wording, persona specification, memory representation, interaction protocol, network topology, model family, and random seed as design variables.

## Standard Baselines

- SCM inventory baselines: base-stock policy and tracking-demand policy.
- RL baselines: IPPO and MAPPO for multi-agent inventory control.
- OR baselines: solver ground truth from Gurobi or Pyomo models for facility, network flow, workforce, TSP, and distribution cases.
- Behavioral baselines: human-subject study results, theory predictions such as auction theory, and repeated-test human response stability.
- Simulation baselines: direct LLM elicitation without simulated interaction, basic role prompting, and simulations without context formation or navigation.

## Evaluation Metrics

- Optimization correctness: accuracy of generated what-if answer, solver feasibility, objective value, cost delta, stockout rate, service level.
- Inventory performance: cumulative reward/profit, holding cost, backlog, stockouts, bullwhip effect, order stability.
- Behavioral alignment: agreement with human aggregate patterns, sign and magnitude of causal effects, distributional similarity, task-specific decision curves.
- Robustness: effect-size changes under perturbations, confidence intervals across seeds, cross-model stability, sensitivity by TRAILS level.
- Trace quality: consistency of reasoning, retrieval of relevant context, prompt compliance, and intervention traceability.

## Datasets in the Literature

- OptiGuide benchmark scenarios: facility, netflow, workforce, TSP, coffee distribution.
- InvAgent simulated demand scenarios: constant, variable, larger variable, seasonal, normal.
- Behavioral social-science benchmarks: Trust Game, auctions, negotiation, bail hearing, job interview, sequential purchasing, crowdfunding, demand estimation.
- Local datasets gathered here: Hugging Face SCM operations data, SCM Q&A, and Walmart inventory records.

## Gaps and Opportunities

- SCM studies often treat LLMs as interfaces, while behavioral studies treat them as subjects. The new framework should merge these views.
- Few SCM experiments audit whether results are stable under prompt, persona, memory, interaction protocol, model, and seed changes.
- Human-vs-agent comparisons in SCM remain thin, especially for procurement, planning, negotiation, and inventory settings.
- Many agent studies rely on realism or believability; SCM experiments need measurable behavioral signatures tied to operational outcomes.
- Current datasets support task simulation, but human benchmark data for SCM professionals is still a gap.

## Recommendations for Our Experiment

- Primary datasets: Use `walmart_inventory_2024` for fast inventory decision prompts, `alalfi_supply_chain_dataset` for richer operational scenarios, and OptiGuide benchmark QAs for solver-grounded what-if tasks.
- Primary baselines: base-stock, tracking-demand, IPPO/MAPPO where feasible, solver ground truth, direct LLM elicitation, and a human-rule heuristic.
- Primary metrics: cost/profit, stockouts, service level, solver-answer accuracy, behavioral alignment against heuristics or human benchmarks, and robustness effect sizes.
- Methodological considerations: Treat each agent run as empirical data. Log prompt, model, seed, persona, memory/context, interaction protocol, action, rationale, and outcome. Claims should be reported only with robustness audits across at least prompt wording, model family, seed, and context specification.
