# Cloned Repositories

## InvAgent
- URL: https://github.com/zefang-liu/InvAgent
- Location: `code/InvAgent/`
- Purpose: LLM-based multi-agent inventory management for supply chains.
- Key files: `src/env.py`, `src/config.py`, `src/baseline.py`, `src/ippo.py`, `src/mappo.py`, `notebooks/autogen.ipynb`
- Requirements: Python packages include `gym`, `gymnasium`, `pyautogen`, `ray`, `torch`, and `scipy`.
- Notes: Requires `OPENAI_API_KEY` for AutoGen notebook runs. Provides direct baselines for the research hypothesis because LLM agents make inventory decisions in a multi-echelon supply-chain environment.

## OptiGuide
- URL: https://github.com/microsoft/OptiGuide
- Location: `code/OptiGuide/`
- Purpose: GenAI for optimization and decision intelligence, including SCM what-if analysis.
- Key files: `what-if/optiguide/optiguide.py`, `what-if/notebook/optiguide_example.ipynb`, `what-if/benchmark/QAs/*.json`, `what-if/benchmark/macro/*.md`
- Requirements: `optiguide`, `gurobipy`, `requests`, `beautifulsoup4`, and LLM API credentials for full runs.
- Notes: The `what-if` benchmark provides structured SCM/OR questions and answer code. Gurobi licensing is a likely blocker for full local reproduction.

## generative_agents
- URL: https://github.com/joonspk-research/generative_agents
- Location: `code/generative_agents/`
- Purpose: Original simulation environment for memory, reflection, planning, and social interaction among LLM agents.
- Key files: `reverie/backend_server/reverie.py`, `reverie/backend_server/maze.py`, `environment/frontend_server/manage.py`, `requirements.txt`
- Requirements: Python 3.9-era dependencies, Django 2.2, OpenAI API key in a generated `utils.py`.
- Notes: Large repository due to environment assets. Best used as an architecture reference unless the experiment runner creates a separate legacy environment.

## butterfly-effect-sim
- URL: https://github.com/angelayejinyi/butterfly-effect-sim
- Location: `code/butterfly-effect-sim/`
- Purpose: Robustness-audit simulations for LLM social simulations.
- Key files: `PD_codes/*.py`, `EC_codes/EC_experiment.py`, `EC_codes/network_generators_powerlaw.py`, `requirements.txt`
- Requirements: `numpy`, `pandas`, `scipy`, `networkx`, `openai`, plotting packages, and Azure/OpenAI credentials for LLM-backed runs.
- Notes: This clone is a compact review artifact. Some large input/result folders described by the README are not included upstream.

## lm-automated-social-science
- URL: https://github.com/KeHang-Zhu/lm-automated-social-science
- Location: `code/lm-automated-social-science/`
- Purpose: Code for automated hypothesis generation, structural causal model generation, and LLM-subject experiments.
- Key files: `src/cli.py`, `src/__main__.py`, `src/Example/*.json`, prompt templates under `src/`
- Requirements: Python 3.9 to 3.11, OpenAI API key, and R/lavaan path for SCM estimation workflows.
- Notes: High relevance to the hypothesis because it operationalizes LLMs as both scientist and subjects. Full runs can be slow and costly.
