# ============================================================
# FinWise AI - LangChain Chains
# ============================================================

from langchain_openai import ChatOpenAI
from langchain_classic.chains import LLMChain

from src.config import MODEL_NAME
from src.prompts import (
    CHAT_PROMPT,
    NARRATIVE_CHAT_TEMPLATE,
    SYSTEM_MESSAGE,
    JSON_SCHEMA,
)


# ============================================================
# CREATE LLM
# ============================================================

def get_llm(api_key: str):
    """
    Create OpenAI Chat Model.

    API key is supplied at runtime.
    """

    if not api_key:
        raise ValueError(
            "OpenAI API key is required."
        )

    return ChatOpenAI(
        model=MODEL_NAME,
        temperature=0.2,
        api_key=api_key,
    )


# ============================================================
# FINANCIAL ANALYSIS CHAIN
# ============================================================

def get_financial_chain(api_key: str):
    """
    Create reusable LLMChain.
    """

    llm = get_llm(api_key)

    chain = LLMChain(
        llm=llm,
        prompt=CHAT_PROMPT,
    )

    return chain


# ============================================================
# RUN FINANCIAL ANALYSIS
# ============================================================

def run_financial_analysis(
    api_key: str,
    inputs: dict,
):
    """
    Run the financial analysis chain.
    """

    chain = get_financial_chain(api_key)

    chain_inputs = {
        "monthly_income": inputs.get("monthly_income", 0),
        "total_expenses": inputs.get("total_expenses", 0),
        "remaining_income": inputs.get("remaining_income", 0),
        "savings": inputs.get("savings", 0),
        "savings_ratio": inputs.get("savings_ratio", 0),
        "expense_ratio": inputs.get("expense_ratio", 0),
        "financial_goal": inputs.get("financial_goal", ""),
        "expense_breakdown": inputs.get("expense_breakdown", {}),
        "preliminary_score": inputs.get("preliminary_score", 0),
        "json_schema": JSON_SCHEMA,
    }

    result = chain.invoke(chain_inputs)

    if isinstance(result, dict):
        return result.get("text", result)

    return result


# ============================================================
# STREAM RECOMMENDATIONS
# ============================================================

def stream_recommendations(
    inputs: dict,
    api_key: str,
):
    """
    Stream financial recommendations.
    """

    llm = get_llm(api_key)

    messages = NARRATIVE_CHAT_TEMPLATE.format_messages(
        monthly_income=inputs.get("monthly_income", 0),
        total_expenses=inputs.get("total_expenses", 0),
        remaining_income=inputs.get("remaining_income", 0),
        savings=inputs.get("savings", 0),
        savings_ratio=inputs.get("savings_ratio", 0),
        expense_ratio=inputs.get("expense_ratio", 0),
        financial_goal=inputs.get("financial_goal", ""),
        expense_breakdown=inputs.get("expense_breakdown", {}),
        preliminary_score=inputs.get("preliminary_score", 0),
    )

    for chunk in llm.stream(messages):

        if chunk.content:
            yield chunk.content


# ============================================================
# MESSAGE DEMO
# ============================================================

def get_message_demo():
    """
    Demonstrates System/Human/AI message structure.
    """

    return {
        "system": SYSTEM_MESSAGE,
        "human": "Analyze my monthly budget.",
        "ai": "I can provide educational budgeting insights.",
    }