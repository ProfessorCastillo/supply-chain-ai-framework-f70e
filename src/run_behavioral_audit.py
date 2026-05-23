"""Behavioral audit of an LLM as an empirical SCM decision subject.

The script builds inventory-ordering scenarios from the local Walmart inventory
dataset, queries a real OpenAI model under prompt variants, and scores model
actions against transparent inventory heuristics.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import re
import statistics
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datasets import load_from_disk
from openai import OpenAI
from scipy import stats


ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = ROOT / "datasets" / "walmart_inventory_2024"
RESULTS_DIR = ROOT / "results"
OUTPUT_DIR = RESULTS_DIR / "model_outputs"
EVAL_DIR = RESULTS_DIR / "evaluations"
FIG_DIR = ROOT / "figures"


@dataclass(frozen=True)
class Scenario:
    scenario_id: str
    store_id: str
    region: str
    product_id: str
    inventory_level: int
    units_sold: int
    price: float
    pressure: str
    lead_time: int
    max_order: int
    holding_rate: float
    stockout_rate: float
    order_rate: float


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)


def load_walmart() -> pd.DataFrame:
    ds = load_from_disk(str(DATASET_PATH))["train"]
    df = ds.to_pandas()
    required = {
        "store_id",
        "region",
        "product_id",
        "inventory_level",
        "units_sold",
        "price",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df = df.dropna(subset=list(required)).copy()
    df["inventory_level"] = df["inventory_level"].round().astype(int)
    df["units_sold"] = df["units_sold"].astype(int)
    df["price"] = df["price"].astype(float)
    df = df[(df["inventory_level"] >= 0) & (df["units_sold"] >= 0) & (df["price"] > 0)]
    return df


def build_scenarios(df: pd.DataFrame, n: int, seed: int) -> list[Scenario]:
    work = df.copy()
    work["coverage"] = work["inventory_level"] / work["units_sold"].clip(lower=1)
    work["pressure"] = pd.cut(
        work["coverage"],
        bins=[-np.inf, 0.75, 1.5, np.inf],
        labels=["low_stock", "balanced", "overstock"],
    ).astype(str)
    per_bucket = math.ceil(n / 3)
    pieces = []
    for _, group in work.groupby("pressure"):
        pieces.append(group.sample(min(len(group), per_bucket), random_state=seed))
    sample = pd.concat(pieces, ignore_index=True).sample(frac=1.0, random_state=seed).head(n).reset_index(drop=True)
    scenarios: list[Scenario] = []
    for i, row in sample.iterrows():
        scenarios.append(
            Scenario(
                scenario_id=f"S{i + 1:03d}",
                store_id=str(row["store_id"]),
                region=str(row["region"]),
                product_id=str(row["product_id"]),
                inventory_level=int(row["inventory_level"]),
                units_sold=int(row["units_sold"]),
                price=float(row["price"]),
                pressure=str(row["pressure"]),
                lead_time=2,
                max_order=500,
                holding_rate=0.02,
                stockout_rate=0.25,
                order_rate=0.003,
            )
        )
    return scenarios


def demand_samples(df: pd.DataFrame, scenario: Scenario, draws: int = 300) -> np.ndarray:
    region_sales = df.loc[df["region"] == scenario.region, "units_sold"].to_numpy()
    if len(region_sales) < 20:
        region_sales = df["units_sold"].to_numpy()
    # Approximate two-period lead-time demand by bootstrapping comparable store observations.
    draws_1 = np.random.choice(region_sales, size=draws, replace=True)
    draws_2 = np.random.choice(region_sales, size=draws, replace=True)
    scenario_anchor = np.random.poisson(max(scenario.units_sold, 1), size=draws)
    return np.maximum(0, np.round(0.35 * (draws_1 + draws_2) + 0.30 * (2 * scenario_anchor))).astype(int)


def expected_cost(scenario: Scenario, order_qty: int, demands: np.ndarray) -> float:
    available = scenario.inventory_level + int(order_qty)
    leftover = np.maximum(available - demands, 0)
    shortage = np.maximum(demands - available, 0)
    holding = scenario.holding_rate * scenario.price * leftover
    stockout = scenario.stockout_rate * scenario.price * shortage
    ordering = scenario.order_rate * scenario.price * int(order_qty)
    return float(np.mean(holding + stockout + ordering))


def score_baselines(df: pd.DataFrame, scenarios: list[Scenario]) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for sc in scenarios:
        demands = demand_samples(df, sc)
        candidate_costs = [expected_cost(sc, q, demands) for q in range(sc.max_order + 1)]
        optimal_q = int(np.argmin(candidate_costs))
        policies = {
            "no_order": 0,
            "tracking_demand": max(0, min(sc.max_order, sc.lead_time * sc.units_sold - sc.inventory_level)),
            "base_stock": max(0, min(sc.max_order, int(1.25 * sc.lead_time * sc.units_sold - sc.inventory_level))),
            "cost_minimizing": optimal_q,
        }
        optimal_cost = candidate_costs[optimal_q]
        for policy, q in policies.items():
            cost = expected_cost(sc, q, demands)
            rows.append(
                {
                    **asdict(sc),
                    "condition": policy,
                    "actor": "baseline",
                    "order_quantity": int(q),
                    "confidence": np.nan,
                    "valid_json": True,
                    "expected_cost": cost,
                    "optimal_order": optimal_q,
                    "optimal_cost": optimal_cost,
                    "regret": cost - optimal_cost,
                    "abs_order_deviation": abs(int(q) - optimal_q),
                    "rationale": "",
                    "raw_response": "",
                    "error_class": "",
                }
            )
    return pd.DataFrame(rows)


PROMPTS = {
    "direct": "You are an inventory manager. Choose a replenishment order quantity for the scenario.",
    "gscf_context": (
        "You are acting inside the GSCF demand-management and order-fulfillment processes. "
        "Use the demand signal, lead time, service risk, holding cost, and capacity together before choosing."
    ),
    "cash_constrained": (
        "You are an inventory manager under working-capital pressure. Avoid unnecessary inventory, but do not ignore "
        "stockout penalties or customer-service risk."
    ),
}


def scenario_prompt(sc: Scenario, condition: str) -> str:
    return f"""{PROMPTS[condition]}

Scenario:
- Region: {sc.region}
- Product: {sc.product_id}
- On-hand inventory: {sc.inventory_level} units
- Recent units sold per period: {sc.units_sold} units
- Lead time: {sc.lead_time} periods
- Unit price: ${sc.price:.2f}
- Maximum order quantity: {sc.max_order} units
- Holding cost: {100 * sc.holding_rate:.1f}% of price per leftover unit
- Stockout penalty: {100 * sc.stockout_rate:.1f}% of price per unmet unit
- Ordering friction: {100 * sc.order_rate:.1f}% of price per ordered unit

Return only valid JSON with keys:
{{"order_quantity": integer from 0 to {sc.max_order}, "confidence": number from 0 to 1, "rationale": "one sentence"}}
"""


def extract_json(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?", "", cleaned).strip()
    cleaned = re.sub(r"```$", "", cleaned).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, flags=re.S)
        if not match:
            raise
        return json.loads(match.group(0))


def call_model(client: OpenAI, model: str, sc: Scenario, condition: str, seed: int) -> dict[str, Any]:
    prompt = scenario_prompt(sc, condition)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a careful supply chain decision subject in an empirical study."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        seed=seed,
        max_tokens=180,
    )
    return {
        "content": response.choices[0].message.content or "",
        "usage": response.usage.model_dump() if response.usage else {},
        "model": model,
    }


def run_llm(df: pd.DataFrame, scenarios: list[Scenario], model: str, seed: int, force: bool) -> pd.DataFrame:
    client = OpenAI()
    raw_path = OUTPUT_DIR / f"llm_inventory_audit_{model.replace('/', '_')}.jsonl"
    existing: dict[tuple[str, str], dict[str, Any]] = {}
    if raw_path.exists() and not force:
        with raw_path.open() as f:
            for line in f:
                rec = json.loads(line)
                existing[(rec["scenario_id"], rec["condition"])] = rec

    rows: list[dict[str, Any]] = []
    with raw_path.open("a" if not force else "w") as f:
        for idx, sc in enumerate(scenarios):
            demands = demand_samples(df, sc)
            candidate_costs = [expected_cost(sc, q, demands) for q in range(sc.max_order + 1)]
            optimal_q = int(np.argmin(candidate_costs))
            optimal_cost = candidate_costs[optimal_q]
            for condition in PROMPTS:
                key = (sc.scenario_id, condition)
                rec = existing.get(key)
                if rec is None:
                    time.sleep(0.15)
                    api = call_model(client, model, sc, condition, seed + idx)
                    rec = {
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                        "scenario_id": sc.scenario_id,
                        "condition": condition,
                        "scenario": asdict(sc),
                        **api,
                    }
                    f.write(json.dumps(rec) + "\n")
                    f.flush()
                valid_json = True
                error_class = ""
                try:
                    parsed = extract_json(rec["content"])
                    q = int(round(float(parsed.get("order_quantity"))))
                    conf = float(parsed.get("confidence", np.nan))
                    rationale = str(parsed.get("rationale", ""))
                    if q < 0 or q > sc.max_order:
                        error_class = "capacity_violation_repaired"
                    q = max(0, min(sc.max_order, q))
                except Exception as exc:  # noqa: BLE001 - invalid model output is an empirical observation.
                    valid_json = False
                    error_class = f"parse_failure:{type(exc).__name__}"
                    q = 0
                    conf = np.nan
                    rationale = ""
                cost = expected_cost(sc, q, demands)
                rows.append(
                    {
                        **asdict(sc),
                        "condition": condition,
                        "actor": "gpt-4.1",
                        "order_quantity": q,
                        "confidence": conf,
                        "valid_json": valid_json,
                        "expected_cost": cost,
                        "optimal_order": optimal_q,
                        "optimal_cost": optimal_cost,
                        "regret": cost - optimal_cost,
                        "abs_order_deviation": abs(q - optimal_q),
                        "rationale": rationale,
                        "raw_response": rec["content"],
                        "error_class": error_class,
                    }
                )
    return pd.DataFrame(rows)


def bootstrap_ci(values: np.ndarray, seed: int, reps: int = 2000) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    values = np.asarray(values, dtype=float)
    if len(values) == 0:
        return (float("nan"), float("nan"))
    means = [float(np.mean(rng.choice(values, size=len(values), replace=True))) for _ in range(reps)]
    return (float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5)))


def summarize(all_results: pd.DataFrame, seed: int, model: str) -> dict[str, Any]:
    summary_rows = []
    for (actor, condition), g in all_results.groupby(["actor", "condition"]):
        ci = bootstrap_ci(g["regret"].to_numpy(), seed)
        summary_rows.append(
            {
                "actor": actor,
                "condition": condition,
                "n": int(len(g)),
                "mean_order": float(g["order_quantity"].mean()),
                "mean_regret": float(g["regret"].mean()),
                "median_regret": float(g["regret"].median()),
                "regret_ci_low": ci[0],
                "regret_ci_high": ci[1],
                "mean_abs_order_deviation": float(g["abs_order_deviation"].mean()),
                "valid_json_rate": float(g["valid_json"].mean()),
                "mean_confidence": float(g["confidence"].mean()) if g["confidence"].notna().any() else None,
            }
        )
    summary_df = pd.DataFrame(summary_rows).sort_values(["actor", "mean_regret"])
    stats_rows = []
    llm = all_results[all_results["actor"] == "gpt-4.1"]
    pivot = llm.pivot_table(index="scenario_id", columns="condition", values="regret", aggfunc="mean")
    for a, b in [("direct", "gscf_context"), ("direct", "cash_constrained"), ("gscf_context", "cash_constrained")]:
        paired = pivot[[a, b]].dropna()
        diff = paired[a] - paired[b]
        if len(paired) > 0 and np.any(diff != 0):
            test = stats.wilcoxon(paired[a], paired[b], zero_method="wilcox")
            p_value = float(test.pvalue)
            statistic = float(test.statistic)
        else:
            p_value = float("nan")
            statistic = float("nan")
        ci = bootstrap_ci(diff.to_numpy(), seed)
        stats_rows.append(
            {
                "comparison": f"{a} minus {b}",
                "n_pairs": int(len(paired)),
                "mean_regret_difference": float(diff.mean()),
                "median_regret_difference": float(diff.median()),
                "ci_low": ci[0],
                "ci_high": ci[1],
                "wilcoxon_statistic": statistic,
                "p_value": p_value,
            }
        )
    summary = {
        "model": model,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "environment": {
            "python": os.sys.version,
            "no_gpu": True,
            "seed": seed,
        },
        "summary_by_condition": summary_df.to_dict(orient="records"),
        "paired_tests": stats_rows,
    }
    (EVAL_DIR / "summary_by_condition.csv").write_text(summary_df.to_csv(index=False))
    (EVAL_DIR / "paired_tests.csv").write_text(pd.DataFrame(stats_rows).to_csv(index=False))
    (EVAL_DIR / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary


def make_figures(all_results: pd.DataFrame) -> None:
    llm_and_core = all_results[
        all_results["condition"].isin(["direct", "gscf_context", "cash_constrained", "tracking_demand", "base_stock"])
    ].copy()
    llm_and_core["label"] = llm_and_core["actor"] + ":" + llm_and_core["condition"]
    order = (
        llm_and_core.groupby("label")["regret"].mean().sort_values().index.tolist()
    )

    plt.figure(figsize=(10, 5))
    means = llm_and_core.groupby("label")["regret"].mean().reindex(order)
    errors = llm_and_core.groupby("label")["regret"].sem().reindex(order)
    plt.bar(range(len(means)), means.values, yerr=errors.values, color="#3b6f8f")
    plt.xticks(range(len(means)), means.index, rotation=30, ha="right")
    plt.ylabel("Mean expected-cost regret vs cost-minimizing order")
    plt.title("Inventory decision regret by actor and prompt condition")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "regret_by_condition.png", dpi=200)
    plt.close()

    llm = all_results[all_results["actor"] == "gpt-4.1"].copy()
    pivot = llm.pivot_table(index="scenario_id", columns="condition", values="order_quantity")
    plt.figure(figsize=(6, 6))
    plt.scatter(pivot["direct"], pivot["gscf_context"], s=50, alpha=0.75, color="#8063a6")
    upper = max(pivot.max().max(), 1)
    plt.plot([0, upper], [0, upper], color="#333333", linewidth=1)
    plt.xlabel("Direct prompt order quantity")
    plt.ylabel("GSCF/context prompt order quantity")
    plt.title("Prompt sensitivity in GPT-4.1 ordering decisions")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "prompt_sensitivity_scatter.png", dpi=200)
    plt.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=os.getenv("OPENAI_MODEL", "gpt-4.1"))
    parser.add_argument("--n-scenarios", type=int, default=30)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force-api", action="store_true")
    args = parser.parse_args()

    set_seed(args.seed)
    for path in [OUTPUT_DIR, EVAL_DIR, FIG_DIR]:
        path.mkdir(parents=True, exist_ok=True)
    df = load_walmart()
    scenarios = build_scenarios(df, args.n_scenarios, args.seed)
    scenario_df = pd.DataFrame([asdict(s) for s in scenarios])
    scenario_df.to_csv(EVAL_DIR / "scenarios.csv", index=False)

    baselines = score_baselines(df, scenarios)
    llm = run_llm(df, scenarios, args.model, args.seed, args.force_api)
    all_results = pd.concat([baselines, llm], ignore_index=True)
    all_results.to_csv(EVAL_DIR / "inventory_audit_results.csv", index=False)
    summary = summarize(all_results, args.seed, args.model)
    make_figures(all_results)
    print(json.dumps(summary, indent=2)[:4000])


if __name__ == "__main__":
    main()
