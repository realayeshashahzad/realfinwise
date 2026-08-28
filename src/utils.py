# ============================================================
# FinWise AI - Utilities
# ============================================================

import json
import re


# ============================================================
# SAFE JSON PARSER
# ============================================================

def safe_json_parse(text):
    """
    Safely parse JSON returned by the LLM.
    """

    if isinstance(text, dict):
        return text

    if not text:
        return {}

    text = str(text).strip()

    # Remove markdown code fences
    text = re.sub(r"```json\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"```\s*", "", text)

    # First attempt
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Try extracting JSON object
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)

    if match:
        try:
            return json.loads(match.group(0))
        except json.JSONDecodeError:
            return {}

    return {}


# ============================================================
# VALIDATE AI RESPONSE
# ============================================================

def validate_financial_response(data):
    """
    Make sure expected keys exist.
    """

    if not isinstance(data, dict):
        data = {}

    defaults = {
        "financial_summary": "",
        "financial_health_score": 0,
        "spending_analysis": [],
        "risk_level": "UNKNOWN",
        "top_priorities": [],
        "budget_recommendations": [],
        "savings_strategy": [],
        "next_month_action_plan": [],
    }

    for key, default in defaults.items():
        if key not in data:
            data[key] = default

    # Score validation
    try:
        score = float(data["financial_health_score"])
        data["financial_health_score"] = max(
            0,
            min(100, round(score))
        )
    except (TypeError, ValueError):
        data["financial_health_score"] = 0

    return data


# ============================================================
# FORMAT EXPENSES
# ============================================================

def format_expenses(expenses):
    """
    Convert expense dictionary into readable text.
    """

    if not expenses:
        return "No expenses provided."

    lines = []

    for category, amount in expenses.items():
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            amount = 0

        lines.append(
            f"{category}: {amount:,.2f}"
        )

    return "\n".join(lines)


# ============================================================
# FORMAT CURRENCY
# ============================================================

def format_currency(amount, currency="PKR"):
    """
    Format monetary value.
    """

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        amount = 0.0

    return f"{currency} {amount:,.2f}"


# ============================================================
# RISK DESCRIPTION
# ============================================================

def risk_description(risk_level):
    descriptions = {
        "LOW": "Your current numbers indicate a relatively healthy pattern.",
        "MEDIUM": "Some areas may need attention and better budgeting.",
        "HIGH": "Your current numbers indicate areas that deserve immediate budgeting attention.",
        "UNKNOWN": "Risk level could not be determined.",
    }

    return descriptions.get(
        str(risk_level).upper(),
        descriptions["UNKNOWN"],
    )