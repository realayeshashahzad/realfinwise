# ============================================================
# FinWise AI
# AI-Powered Personal Financial Analysis
# ============================================================

import os

import streamlit as st
from dotenv import load_dotenv

from src.config import (
    APP_TITLE,
    APP_ICON,
    MODEL_NAME,
    CURRENCY_OPTIONS,
    FINANCIAL_GOAL_OPTIONS,
    EXPENSE_CATEGORIES,
    FINANCIAL_DISCLAIMER,
)

from src.financial_calculator import (
    calculate_financials,
)

from src.chains import (
    run_financial_analysis,
    stream_recommendations,
)

from src.cache_manager import (
    configure_cache,
)

from src.utils import (
    safe_json_parse,
    validate_financial_response,
    format_currency,
)


# ============================================================
# LOAD ENVIRONMENT
# ============================================================

load_dotenv()


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
)


# ============================================================
# HEADER
# ============================================================

st.title("💰 FinWise AI")

st.subheader(
    "AI-Powered Personal Financial Analysis "
    "and Smart Budget Assistant"
)

st.caption(
    "Python + LangChain + OpenAI + Streamlit"
)

st.warning(FINANCIAL_DISCLAIMER)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("⚙️ FinWise AI")

    st.write(
        """
        FinWise AI analyzes your monthly financial
        numbers and generates educational budgeting
        insights.
        """
    )

    st.divider()

    st.subheader("Model")

    st.code(MODEL_NAME)

    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="Enter your API key",
        help="Your key is used at runtime.",
    )

    st.divider()

    cache_option = st.selectbox(
        "Caching",
        [
            "Disabled",
            "InMemoryCache",
            "SQLiteCache",
        ],
    )

    if st.button("🔄 Reset Session"):

        for key in list(st.session_state.keys()):
            del st.session_state[key]

        st.rerun()

    st.divider()

    st.info(
        "Educational prototype only. "
        "Not financial advice."
    )


# ============================================================
# CACHE
# ============================================================

cache_status = configure_cache(
    cache_option
)

st.sidebar.caption(
    f"Cache: {cache_status}"
)


# ============================================================
# INPUT FORM
# ============================================================

st.header("📊 Monthly Financial Information")

with st.form("financial_form"):

    col1, col2, col3 = st.columns(3)

    with col1:

        monthly_income = st.number_input(
            "Monthly Income",
            min_value=0.0,
            value=50000.0,
            step=1000.0,
        )

    with col2:

        current_savings = st.number_input(
            "Current Monthly Savings",
            min_value=0.0,
            value=5000.0,
            step=500.0,
        )

    with col3:

        currency = st.selectbox(
            "Currency",
            CURRENCY_OPTIONS,
        )

    financial_goal = st.selectbox(
        "Financial Goal",
        FINANCIAL_GOAL_OPTIONS,
    )

    st.subheader("💸 Expenses")

    expense_values = {}

    columns = st.columns(3)

    for index, category in enumerate(
        EXPENSE_CATEGORIES
    ):

        with columns[index % 3]:

            expense_values[category] = st.number_input(
                category,
                min_value=0.0,
                value=0.0,
                step=500.0,
                key=f"expense_{index}",
            )

    submitted = st.form_submit_button(
        "🚀 Analyze My Finances",
        use_container_width=True,
    )


# ============================================================
# ANALYSIS
# ============================================================

if submitted:

    if not api_key:

        st.error(
            "Please enter your OpenAI API key in the sidebar."
        )

        st.stop()

    # --------------------------------------------------------
    # Python calculations
    # --------------------------------------------------------

    calculations = calculate_financials(
        monthly_income=monthly_income,
        expenses=expense_values,
        savings=current_savings,
    )

    # --------------------------------------------------------
    # Financial overview
    # --------------------------------------------------------

    st.header("📈 Financial Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Monthly Income",
            format_currency(
                calculations["monthly_income"],
                currency,
            ),
        )

    with col2:

        st.metric(
            "Total Expenses",
            format_currency(
                calculations["total_expenses"],
                currency,
            ),
        )

    with col3:

        st.metric(
            "Remaining",
            format_currency(
                calculations["remaining_income"],
                currency,
            ),
        )

    with col4:

        st.metric(
            "Current Savings",
            format_currency(
                calculations["savings"],
                currency,
            ),
        )

    # --------------------------------------------------------
    # Ratios
    # --------------------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Savings Ratio",
            f'{calculations["savings_ratio"]:.1f}%',
        )

    with col2:

        st.metric(
            "Expense Ratio",
            f'{calculations["expense_ratio"]:.1f}%',
        )

    with col3:

        st.metric(
            "Preliminary Score",
            f'{calculations["preliminary_score"]}/100',
        )

    st.divider()

    # --------------------------------------------------------
    # Python result
    # --------------------------------------------------------

    with st.expander(
        "🔍 View Python Calculations"
    ):

        st.json(calculations)

    # --------------------------------------------------------
    # Prepare AI inputs
    # --------------------------------------------------------

    ai_inputs = {
        **calculations,
        "financial_goal": financial_goal,
    }

    # --------------------------------------------------------
    # AI Analysis
    # --------------------------------------------------------

    st.header("🤖 AI Financial Analysis")

    try:

        with st.spinner(
            "FinWise AI is analyzing your financial data..."
        ):

            raw_result = run_financial_analysis(
                api_key=api_key,
                inputs=ai_inputs,
            )

        parsed_result = safe_json_parse(
            raw_result
        )

        result = validate_financial_response(
            parsed_result
        )

    except Exception as error:

        st.error(
            "AI analysis failed."
        )

        st.exception(error)

        st.stop()

    # --------------------------------------------------------
    # AI Health Score
    # --------------------------------------------------------

    score = result["financial_health_score"]

    if score == 0:
        score = calculations["preliminary_score"]

    st.subheader("❤️ Financial Health Score")

    st.metric(
        "Health Score",
        f"{score}/100",
    )

    st.progress(
        min(max(score, 0), 100) / 100
    )

    # --------------------------------------------------------
    # Risk
    # --------------------------------------------------------

    risk = result.get(
        "risk_level",
        calculations["risk_level"],
    )

    if risk == "HIGH":

        st.error(
            f"Risk Level: {risk}"
        )

    elif risk == "MEDIUM":

        st.warning(
            f"Risk Level: {risk}"
        )

    else:

        st.success(
            f"Risk Level: {risk}"
        )

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    st.subheader(
        "📝 Financial Summary"
    )

    st.info(
        result.get(
            "financial_summary",
            "No summary returned.",
        )
    )

    # --------------------------------------------------------
    # Spending Analysis
    # --------------------------------------------------------

    st.subheader(
        "💸 Spending Analysis"
    )

    spending_analysis = result.get(
        "spending_analysis",
        [],
    )

    if spending_analysis:

        for item in spending_analysis:

            if not isinstance(item, dict):
                continue

            category = item.get(
                "category",
                "Category",
            )

            observation = item.get(
                "observation",
                "",
            )

            recommendation = item.get(
                "recommendation",
                "",
            )

            with st.expander(category):

                st.write(
                    f"**Observation:** {observation}"
                )

                st.write(
                    f"**Recommendation:** {recommendation}"
                )

    else:

        st.write(
            "No detailed spending analysis returned."
        )

    # --------------------------------------------------------
    # Priorities
    # --------------------------------------------------------

    st.subheader(
        "🎯 Top Priorities"
    )

    priorities = result.get(
        "top_priorities",
        [],
    )

    if priorities:

        for item in priorities:
            st.write(f"✅ {item}")

    # --------------------------------------------------------
    # Budget
    # --------------------------------------------------------

    st.subheader(
        "💰 Budget Recommendations"
    )

    recommendations = result.get(
        "budget_recommendations",
        [],
    )

    if recommendations:

        for item in recommendations:
            st.write(f"• {item}")

    # --------------------------------------------------------
    # Savings
    # --------------------------------------------------------

    st.subheader(
        "🏦 Savings Strategy"
    )

    savings_strategy = result.get(
        "savings_strategy",
        [],
    )

    if savings_strategy:

        for item in savings_strategy:
            st.write(f"• {item}")

    # --------------------------------------------------------
    # Next Month
    # --------------------------------------------------------

    st.subheader(
        "📅 Next-Month Action Plan"
    )

    action_plan = result.get(
        "next_month_action_plan",
        [],
    )

    if action_plan:

        for index, item in enumerate(
            action_plan,
            start=1,
        ):

            st.write(
                f"{index}. {item}"
            )

    # --------------------------------------------------------
    # Streaming
    # --------------------------------------------------------

    st.divider()

    st.header(
        "⚡ Live AI Recommendation"
    )

    try:

        streamed_text = st.write_stream(
            stream_recommendations(
                inputs=ai_inputs,
                api_key=api_key,
            )
        )

        if streamed_text:

            st.session_state[
                "last_recommendation"
            ] = streamed_text

    except Exception as error:

        st.error(
            "Streaming failed."
        )

        st.exception(error)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "FinWise AI • Educational prototype • "
    "Informational purposes only • "
    "Not financial advice"
)