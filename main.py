import streamlit as st
import pandas as pd
import plotly.express
import plotly.graph_objects as go
from features.transactions import transactions
from features.budgets import budgets
from features.analytics import analytics
from features.smart_assistant import smart_assistant
from features.data_management import data_management

# --- App Configuration ---
st.set_page_config(
    page_title="Finance Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom Styling ---
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #4CAF50;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stMetric {
        border: 1px solid #ddd;
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)


# --- Page Functions ---

def transactions_page():
    st.title("💳 Transactions")
    
    with st.container():
        st.header("Monthly Balance")
        balance_data = transactions.get_balance()
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Income", f"₹{balance_data['total_income'] / 100:.2f}", delta_color="normal")
        col2.metric("Total Expense", f"₹{balance_data['total_expense'] / 100:.2f}", delta_color="inverse")
        col3.metric("Net Balance", f"₹{balance_data['net_balance'] / 100:.2f}", delta_color="off")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        with st.expander("Add New Expense", expanded=False):
            with st.form("add_expense_form", clear_on_submit=True):
                expense_amount = st.number_input("Amount", min_value=0.0, step=0.01, format="%.2f")
                expense_category = st.selectbox("Category", transactions.EXPENSE_CATEGORIES)
                expense_description = st.text_input("Description")
                if st.form_submit_button("Add Expense"):
                    if transactions.add_expense(expense_amount, expense_category, expense_description):
                        st.success("Expense added successfully!")
                    else:
                        st.error("Failed to add expense.")
    with col2:
        with st.expander("Add New Income", expanded=False):
            with st.form("add_income_form", clear_on_submit=True):
                income_amount = st.number_input("Amount", min_value=0.0, step=0.01, format="%.2f")
                income_category = st.selectbox("Category", transactions.INCOME_CATEGORIES)
                income_description = st.text_input("Description")
                if st.form_submit_button("Add Income"):
                    if transactions.add_income(income_amount, income_category, income_description):
                        st.success("Income added successfully!")
                    else:
                        st.error("Failed to add income.")

    st.markdown("---")

    st.header("Recent Transactions")
    filter_choice = st.selectbox("Filter by:", ["All", "Last 7 days", "Only expenses", "Only income"])
    transaction_data = transactions.list_transactions(filter_choice)
    if transaction_data:
        df = pd.DataFrame(transaction_data, columns=["Date", "Type", "Category", "Description", "Amount"])
        df["Amount"] = pd.to_numeric(df["Amount"]) / 100
        st.dataframe(df.style.format({"Amount": "₹{:.2f}"}), use_container_width=True)
    else:
        st.info("No transactions to display.")

    with st.expander("Delete Transactions"):
        transactions_with_index = transactions.get_transactions()
        if transactions_with_index:
            transaction_choices = [f"{i}: {t[1][0]} | {t[1][2]} | ₹{int(t[1][4])/100:.2f}" for i, t in enumerate(transactions_with_index)]
            selected_str = st.selectbox("Select transaction to delete", transaction_choices)
            if st.button("Delete Selected Transaction"):
                selected_idx = int(selected_str.split(":")[0])
                original_idx = transactions_with_index[selected_idx][0]
                if transactions.delete_transaction(original_idx):
                    st.success("Transaction deleted.")
                else:
                    st.error("Failed to delete.")
        if st.checkbox("Show Advanced Options"):
            st.error("Warning: The following action is irreversible.")
            if st.checkbox("I understand and wish to proceed."):
                if st.button("Delete ALL Transactions"):
                    if transactions.delete_all_transactions():
                        st.success("All transactions have been deleted.")
                        st.experimental_rerun()
                    else:
                        st.error("Failed to delete all transactions.")

def budgets_page():
    st.title("🎯 Budgets")

    with st.container():
        st.header("Set or Update Budget")
        with st.form("set_budget_form", clear_on_submit=True):
            category = st.selectbox("Category", transactions.EXPENSE_CATEGORIES)
            amount = st.number_input("Monthly Budget", min_value=0.0, step=10.0, format="%.2f")
            if st.form_submit_button("Set Budget"):
                if budgets.set_budget(category, amount):
                    st.success(f"Budget for {category} updated to ₹{amount:.2f}")
                else:
                    st.error("Failed to set budget.")
    
    st.markdown("---")

    with st.expander("Delete Budget"):
        budgets_list = list(budgets.get_budgets().keys())
        if budgets_list:
            budget_to_delete = st.selectbox("Select budget to delete", budgets_list)
            if st.button("Delete Budget"):
                if budgets.delete_budget(budget_to_delete):
                    st.success(f"Budget for {budget_to_delete} deleted.")
                else:
                    st.error("Failed to delete budget.")
        else:
            st.info("No budgets to delete.")

    st.header("Budget Summary")
    summary = budgets.get_budget_summary()
    if summary and summary["Total Budget"] > 0:
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Budget", f"₹{summary['Total Budget']:.2f}")
        col2.metric("Total Spent", f"₹{summary['Total Spent']:.2f}")
        col3.metric("Remaining", f"₹{summary['Remaining']:.2f}")

        if summary["Over-budget Categories"]:
            st.warning("Over-budget Categories:")
            for cat in summary["Over-budget Categories"]:
                st.write(f"- {cat['Category']} by ₹{cat['Overspend']:.2f}")
        else:
            st.success("All budgets are on track!")
    else:
        st.info("No budget summary to display. Set a budget to get started.")

    st.markdown("---")
    
    st.header("Category Budget Status")
    budget_status_data = budgets.get_budget_status()
    if budget_status_data:
        df = pd.DataFrame(budget_status_data)
        df['Utilization'] = df['Utilization'] / 100
        st.dataframe(
            df.style.format({
                "Budget": "₹{:.2f}",
                "Spent": "₹{:.2f}",
                "Remaining": "₹{:.2f}",
                "Utilization": "{:.1%}"
            }),
            column_config={
                "Utilization": st.column_config.ProgressColumn(
                    "Utilization",
                    format="%.1f%%",
                    min_value=0,
                    max_value=1,
                ),
            },
            use_container_width=True
        )
    else:
        st.info("No budgets set.")

def analytics_page():
    st.title("📊 Analytics")

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["Spending", "Income", "Savings", "Financial Health", "Spending vs. Income"])

    with tab1:
        st.header("Spending Analysis")
        spending_data = analytics.get_spending_analysis()
        if spending_data:
            col1, col2 = st.columns([2, 1])
            with col1:
                df_spending = pd.DataFrame(spending_data["category_breakdown"])
                fig = go.Figure(
                    data=[
                        go.Pie(
                            labels=df_spending["Category"],
                            values=df_spending["Amount"]
                        )
                    ]
                )

                fig.update_layout(title="Spending by Category")
                st.plotly_chart(fig, use_container_width=True)
            with col2:
                st.metric("Total Spent this Month", f"₹{spending_data['total_spent']:.2f}")
                st.metric("Avg Daily Expense", f"₹{spending_data['avg_daily_expense']:.2f}")

                mom_change = spending_data.get('mom_change', 0)
                if mom_change != float('inf'):
                    st.metric("Month-over-Month Change", f"{mom_change:.2f}%")
                else:
                    st.metric("Month-over-Month Change", "N/A (no spending last month)")

                st.write("**Top 3 Categories:**")
                st.dataframe(pd.DataFrame(spending_data["top_categories"]), hide_index=True)
        else:
            st.info("No spending data.")

    with tab2:
        st.header("Income Analysis")
        income_data = analytics.get_income_analysis()
        if income_data:
            processed_income = analytics.process_income_breakdown(income_data)
            if processed_income:
                col1, col2 = st.columns([2, 1])
                with col1:
                    fig = go.Figure(
                        data=[
                            go.Bar(
                                x=processed_income["sources"],
                                y=processed_income["amounts"]
                            )
                        ]
                    )
                    fig.update_layout(title="Income by Source")
                    st.plotly_chart(fig, use_container_width=True)
                with col2:
                    st.metric("Total Income this Month", f"₹{income_data['total_income']:.2f}")
            else:
                st.info("No income data to process.")
        else:
            st.info("No income data.")

    with tab3:
        st.header("Savings Analysis")
        savings_data = analytics.get_savings_analysis()
        if savings_data:
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Income", f"₹{savings_data['total_income']:.2f}")
            col2.metric("Total Expenses", f"₹{savings_data['total_expenses']:.2f}")
            col3.metric("Savings", f"₹{savings_data['savings_total']:.2f}")
            
            rate = savings_data["savings_rate"]
            st.progress(rate / 100 if rate > 0 else 0)
            st.write(f"**Savings Rate: {rate:.2f}%**")
        else:
            st.info("No savings data.")
        
    with tab4:
        st.header("Financial Health Score")
        health_score_data = analytics.get_financial_health_score()
        if health_score_data:
            score = health_score_data['score']
            st.metric("Your Score", f"{score}/100")
            st.progress(score / 100)
            st.write(f"**Interpretation:** {health_score_data['interpretation']}")
            with st.expander("See Score Breakdown"):
                st.table(pd.DataFrame(health_score_data["breakdown"].items(), columns=["Factor", "Points"]))
        else:
            st.info("Score could not be calculated.")

    with tab5:
        st.header("Spending vs. Income Analysis")
        svi_data = analytics.get_spending_vs_income_analysis()
        if svi_data:
            st.metric("Total Income", f"₹{svi_data['total_income']:.2f}")
            st.metric("Total Spending", f"₹{svi_data['total_spending']:.2f}")

            ratio = svi_data['ratio']
            if ratio != float('inf'):
                fig = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=ratio,
                    title={'text': "Spending-to-Income Ratio (%)"},
                    gauge={'axis': {'range': [None, 100]},
                           'bar': {'color': "darkblue"},
                           'steps': [
                               {'range': [0, 50], 'color': "green"},
                               {'range': [50, 80], 'color': "orange"},
                               {'range': [80, 100], 'color': "red"}],
                           'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 90}}))
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.warning("No income recorded for this month. Ratio cannot be calculated.")
        else:
            st.info("No data available for spending vs. income analysis.")

    with st.expander("Generate Full Monthly Report"):
        if st.button("Generate Report"):
            report_data = analytics.get_monthly_report()
            if report_data:
                st.write("**Income Summary**")
                st.dataframe(pd.DataFrame(report_data["income_summary"]["by_source"]), hide_index=True)
                st.write("**Expense Summary**")
                st.dataframe(pd.DataFrame(report_data["expense_summary"]["by_category"]), hide_index=True)
                st.write("**Budget Status**")
                st.dataframe(pd.DataFrame(report_data["budget_status"]), hide_index=True)
                st.write("**Top 5 Transactions**")
                st.dataframe(pd.DataFrame(report_data["top_5_transactions"]), hide_index=True)
            else:
                st.warning("Could not generate report.")

def smart_assistant_page():
    st.title("🤖 Smart Assistant")

    st.header("Daily Financial Check")
    daily_check = smart_assistant.daily_financial_check()
    st.metric("Today's Spending", f"₹{daily_check['today_spending']:.2f}")
    st.info(f"**Quick Tip:** {daily_check['quick_tip']}")
    
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.header("Spending Alerts")
        alerts = smart_assistant.get_spending_alerts()
        for alert in alerts:
            if "Warning" in alert:
                st.warning(alert)
            elif "Alert" in alert:
                st.error(alert)
            else:
                st.info(alert)
    with col2:
        st.header("Savings Opportunities")
        opportunities = smart_assistant.get_savings_opportunities()
        for opp in opportunities:
            st.success(opp)

    with st.expander("View Smart Recommendations"):
        recommendations = smart_assistant.get_smart_recommendations()
        for rec in recommendations:
            st.write(f"- {rec}")
            
    st.info(f"**Goals Management:** {smart_assistant.get_goals_management()}")

    st.markdown("---")
    st.header("Financial Insights")
    insights = smart_assistant.provide_financial_insights()
    for insight in insights:
        st.info(insight)

def data_management_page():
    st.title("📦 Data Management")

    st.header("Export Data")
    col1, col2 = st.columns(2)
    with col1:
        csv_data = data_management.export_transactions_csv()
        if csv_data:
            st.download_button("Export as CSV", csv_data, "transactions.csv", "text/csv")
    with col2:
        json_data = data_management.export_transactions_json()
        if json_data:
            st.download_button("Export as JSON", json_data, "transactions.json", "application/json")
    
    st.markdown("---")

    st.header("Import Data")
    uploaded_file = st.file_uploader("Import from CSV", type="csv")
    if uploaded_file:
        result = data_management.import_transactions_csv(uploaded_file)
        if "success" in result:
            st.success(result["success"])
        else:
            st.error(result["error"])

    st.markdown("---")

    st.header("Backup and Restore")
    if st.button("Create New Backup"):
        result = data_management.create_backup()
        if "success" in result:
            st.success(result["success"])
        else:
            st.error(result["error"])
            
    backups = data_management.get_backups()
    if backups:
        selected_backup = st.selectbox("Select a backup to restore", backups)
        if st.button("Restore from Backup"):
            result = data_management.restore_backup(selected_backup)
            if "success" in result:
                st.success(result["success"])
            else:
                st.error(result["error"])
    else:
        st.info("No backups found.")

def main():
    st.sidebar.title("Navigation")
    
    page_options = {
        "Transactions": "💳",
        "Budgets": "🎯",
        "Analytics": "📊",
        "Smart Assistant": "🤖",
        "Data Management": "📦",
    }
    
    selection = st.sidebar.radio(
        "Go to",
        list(page_options.keys()),
        format_func=lambda page: f"{page_options[page]} {page}"
    )

    st.markdown('<p class="main-header">Personal Finance Tracker</p>', unsafe_allow_html=True)
    
    page_map = {
        "Transactions": transactions_page,
        "Budgets": budgets_page,
        "Analytics": analytics_page,
        "Smart Assistant": smart_assistant_page,
        "Data Management": data_management_page,
    }
    page_map[selection]()

if __name__ == "__main__":
    main()
