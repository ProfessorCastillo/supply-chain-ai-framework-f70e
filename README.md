# Empirical Supply Chain Research in the Prompt Age

This workspace contains a compact research execution for a conceptual/empirical paper on SCM methods when LLMs and agentic AI systems become empirical subjects. The study combines literature synthesis with a real GPT-4.1 behavioral audit on inventory-ordering decisions.

## Key Findings

- GPT-4.1 produced valid structured decisions for all 90 inventory audit calls.
- Prompt framing changed operational behavior: mean regret was 522.43 for the cash-constrained prompt, 675.35 for the direct prompt, and 998.94 for the GSCF/context prompt.
- GSCF/context framing increased over-ordering in overstock cases, showing that richer SCM context can alter the measured construct.
- The report proposes four agent-native empirical design types, an LLM-subject validity threat typology, reporting standards, and a GSCF research agenda.

## Reproduce

```bash
source .venv/bin/activate
python src/run_behavioral_audit.py --n-scenarios 30 --model gpt-4.1
python src/make_report_pdf.py
```

Use `--force-api` to discard cached raw model outputs and call the API again.

## File Structure

- `planning.md`: motivation, novelty, and preregistered plan.
- `REPORT.md`: primary research report with results and framework.
- `REPORT.pdf`: PDF version of the report.
- `src/run_behavioral_audit.py`: scenario generation, GPT-4.1 calls, scoring, statistics, and figures.
- `src/make_report_pdf.py`: PDF generation from the markdown report.
- `results/model_outputs/`: cached raw GPT-4.1 outputs.
- `results/evaluations/`: scored scenario results and statistical summaries.
- `figures/`: generated visualizations.
- `literature_review.md` and `resources.md`: pre-gathered research context and resource catalog.
