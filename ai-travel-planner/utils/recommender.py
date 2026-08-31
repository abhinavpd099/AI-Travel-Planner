"""
Destination Recommendation Engine — rule-based (AI-assisted prototype).
Structured so an LLM API can later replace or augment `score_destination()`.
"""

import os
import pandas as pd
import numpy as np

# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

_DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "destinations.csv")


def load_destinations() -> pd.DataFrame:
    """Load the destinations dataset. Returns an empty DataFrame on failure."""
    try:
        df = pd.read_csv(_DATA_PATH)
        return df
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return pd.DataFrame()


# ---------------------------------------------------------------------------
# Scoring helpers
# ---------------------------------------------------------------------------

def _parse_list_col(value: str) -> list[str]:
    """Convert a comma-separated string column value into a clean list."""
    return [v.strip() for v in str(value).split(",")]


def score_destination(row: pd.Series, budget_per_day: float, days: int,
                      travel_style: str, activities: list[str], month: str) -> float:
    """
    Rule-based scoring function (0–100).
    Replace the body of this function with an LLM call for richer scoring.
    """
    score = 0.0

    # 1. Budget fit (0–30 pts) — penalise if too expensive, reward if affordable
    daily_cost = float(row.get("average_daily_cost", 9999))
    if daily_cost <= budget_per_day:
        ratio = budget_per_day / max(daily_cost, 1)
        score += min(30, 10 + (ratio - 1) * 10)
    else:
        overshoot = (daily_cost - budget_per_day) / budget_per_day
        score += max(0, 20 - overshoot * 40)

    # 2. Ideal days match (0–15 pts)
    ideal = int(row.get("ideal_days", 3))
    day_diff = abs(days - ideal)
    score += max(0, 15 - day_diff * 3)

    # 3. Travel-style match (0–20 pts)
    dest_types = _parse_list_col(row.get("travel_type", ""))
    if any(travel_style.lower() in t.lower() for t in dest_types):
        score += 20
    elif travel_style.lower() in str(row).lower():
        score += 10

    # 4. Activity match (0–20 pts)
    dest_activities = _parse_list_col(row.get("activities", ""))
    matched = sum(1 for a in activities if any(a.lower() in d.lower() for d in dest_activities))
    score += min(20, matched * 5)

    # 5. Best-month match (0–10 pts)
    best_months = _parse_list_col(row.get("best_months", ""))
    if any(month.lower() in m.lower() for m in best_months):
        score += 10

    # 6. Student-friendliness & safety bonus (0–5 pts)
    if str(row.get("student_friendly", "False")).lower() == "true":
        score += 3
    score += float(row.get("safety_score", 5)) * 0.2

    return round(score, 2)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def get_recommendations(budget: float, days: int, travel_style: str,
                         activities: list[str], month: str,
                         num_travelers: int = 1, top_n: int = 5) -> pd.DataFrame:
    """
    Return the top_n recommended destinations scored against user preferences.

    Parameters
    ----------
    budget        : total trip budget in INR
    days          : number of travel days
    travel_style  : e.g. "Adventure", "Relaxation"
    activities    : list of preferred activities
    month         : travel month name (e.g. "December")
    num_travelers : number of students
    top_n         : how many recommendations to return
    """
    df = load_destinations()
    if df.empty:
        return df

    budget_per_person = budget / max(num_travelers, 1)
    budget_per_day = budget_per_person / max(days, 1)

    df["match_score"] = df.apply(
        lambda row: score_destination(row, budget_per_day, days, travel_style, activities, month),
        axis=1,
    )

    # Estimated total trip cost for the group
    df["estimated_total_cost"] = (
        df["average_daily_cost"] * days * num_travelers
    ).astype(int)

    df["cost_per_person"] = (df["average_daily_cost"] * days).astype(int)

    ranked = df.sort_values("match_score", ascending=False).head(top_n)
    return ranked[
        ["destination", "state", "travel_type", "activities",
         "average_daily_cost", "estimated_total_cost", "cost_per_person",
         "safety_score", "popularity_score", "match_score", "ideal_days"]
    ].reset_index(drop=True)
