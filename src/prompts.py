# ============================================================
# FinWise AI - Prompts
# ============================================================

from langchain_core.prompts import (
    PromptTemplate,
    ChatPromptTemplate,
)


# ============================================================
# JSON OUTPUT SCHEMA
# ============================================================

JSON_SCHEMA = """
{
    "financial_summary": "short educational summary",
    "financial_health_score": 0,
    "spending_analysis": [
        {
            "category": "category name",
            "observation": "observation",
            "recommendation": "recommendation"
        }
    ],
    "risk_level": "LOW | MEDIUM | HIGH",
    "top_priorities": [],
    "budget_recommendations": [],
    "savings_strategy": [],
    "next_month_action_plan": []
}
"""


# ============================================================
# SYSTEM PROMPT
# ============================================================

SYSTEM_MESSAGE = """
You are FinWise AI, an educational personal-finance analysis assistant.

Your job is to analyze the financial numbers provided by the user and
generate educational budgeting insights.

IMPORTANT SAFETY RULES:
- Do not guarantee financial outcomes.
- Do not present yourself as a licensed financial advisor.
- Do not recommend specific investments, securities, or financial products.
- Do not tell the user to make a specific investment.
- Focus on budgeting, saving habits, expense awareness, debt awareness,
  and general financial planning.
- Clearly state that the result is educational information.
- Base calculations on the numbers provided.
- Never invent financial information.

Return ONLY valid JSON matching the requested schema.
"""


# ============================================================
# PROMPT TEMPLATE
# ============================================================

FINANCIAL_PROMPT_TEMPLATE = """
Analyze the following monthly financial information.

Monthly income:
{monthly_income}

Total expenses:
{total_expenses}

Remaining income:
{remaining_income}

Current savings:
{savings}

Savings ratio:
{savings_ratio}%

Expense ratio:
{expense_ratio}%

Financial goal:
{financial_goal}

Expense breakdown:
{expense_breakdown}

Preliminary Python health score:
{preliminary_score}

Return ONLY JSON using this exact structure:

{json_schema}
"""


CHAT_PROMPT = PromptTemplate(
    input_variables=[
        "monthly_income",
        "total_expenses",
        "remaining_income",
        "savings",
        "savings_ratio",
        "expense_ratio",
        "financial_goal",
        "expense_breakdown",
        "preliminary_score",
        "json_schema",
    ],
    template=FINANCIAL_PROMPT_TEMPLATE,
)


# ============================================================
# STREAMING CHAT TEMPLATE
# ============================================================

NARRATIVE_HUMAN_TEMPLATE = """
Using the following financial information:

Monthly income: {monthly_income}
Total expenses: {total_expenses}
Remaining income: {remaining_income}
Current savings: {savings}
Savings ratio: {savings_ratio}%
Expense ratio: {expense_ratio}%
Financial goal: {financial_goal}
Expense breakdown: {expense_breakdown}
Preliminary score: {preliminary_score}

Write a concise educational financial recommendation.

Include:
1. Overall financial situation
2. Most important spending observation
3. Practical budgeting suggestion
4. Savings suggestion
5. Next-month action

Do not guarantee financial results.
Do not provide investment advice.

Keep the response clear and practical.
"""


NARRATIVE_CHAT_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_MESSAGE),
        ("human", NARRATIVE_HUMAN_TEMPLATE),
    ]
)