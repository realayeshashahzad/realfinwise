# ============================================================
# FinWise AI - Financial Calculator
# ============================================================


def calculate_financials(
    monthly_income,
    expenses,
    savings,
):
    """
    Perform deterministic financial calculations.

    No AI is used in this file.
    """

    monthly_income = float(monthly_income or 0)
    savings = float(savings or 0)

    # Make sure expenses are numeric
    clean_expenses = {}

    for category, amount in expenses.items():
        try:
            clean_expenses[category] = float(amount or 0)
        except (TypeError, ValueError):
            clean_expenses[category] = 0.0

    # Total expenses
    total_expenses = sum(clean_expenses.values())

    # Remaining income
    remaining_income = monthly_income - total_expenses

    # Avoid division by zero
    if monthly_income > 0:
        savings_ratio = (savings / monthly_income) * 100
        expense_ratio = (total_expenses / monthly_income) * 100
    else:
        savings_ratio = 0.0
        expense_ratio = 0.0

    # Debt amount
    debt = clean_expenses.get("Loan / Debt", 0.0)

    if monthly_income > 0:
        debt_ratio = (debt / monthly_income) * 100
    else:
        debt_ratio = 0.0

    # ========================================================
    # Preliminary Health Score
    # ========================================================

    score = 50.0

    # Savings contribution
    if savings_ratio >= 20:
        score += 20
    elif savings_ratio >= 10:
        score += 10
    elif savings_ratio > 0:
        score += 5
    else:
        score -= 10

    # Expense ratio
    if expense_ratio <= 60:
        score += 20
    elif expense_ratio <= 80:
        score += 10
    elif expense_ratio <= 100:
        score -= 5
    else:
        score -= 20

    # Remaining income
    if remaining_income > 0:
        score += 5
    elif remaining_income < 0:
        score -= 15

    # Debt burden
    if debt_ratio > 40:
        score -= 15
    elif debt_ratio > 25:
        score -= 10
    elif debt_ratio > 10:
        score -= 5

    # Clamp score
    score = max(0, min(100, round(score)))

    # Risk level
    if score >= 70:
        risk_level = "LOW"
    elif score >= 45:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    return {
        "monthly_income": monthly_income,
        "total_expenses": total_expenses,
        "remaining_income": remaining_income,
        "savings": savings,
        "savings_ratio": round(savings_ratio, 2),
        "expense_ratio": round(expense_ratio, 2),
        "debt": debt,
        "debt_ratio": round(debt_ratio, 2),
        "preliminary_score": score,
        "risk_level": risk_level,
        "expense_breakdown": clean_expenses,
    }