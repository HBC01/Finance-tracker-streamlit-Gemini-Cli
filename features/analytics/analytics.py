from datetime import datetime, timedelta
from collections import defaultdict

def parse_date_string(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return datetime.strptime(date_str, "%Y-%m-%d")

def _get_transactions_and_budgets():
    """Helper function to read transactions and budgets from files."""
    transactions = []
    try:
        with open("database/transactions.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) == 5:
                    date, type, category, description, amount = parts
                    transactions.append({"date": date, "type": type, "category": category, "description": description, "amount": int(amount)})
    except FileNotFoundError:
        pass

    budgets_data = {}
    try:
        with open("database/budgets.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) == 2:
                    category, amount = parts
                    budgets_data[category] = int(amount)
    except FileNotFoundError:
        pass
    
    return transactions, budgets_data

def get_spending_analysis():
    """Provides insights into spending patterns, including month-over-month comparison."""
    transactions, _ = _get_transactions_and_budgets()
    
    now = datetime.now()
    current_month = now.strftime("%Y-%m")
    
    # Calculate previous month
    prev_month_date = now.replace(day=1) - timedelta(days=1)
    prev_month = prev_month_date.strftime("%Y-%m")

    monthly_expenses = defaultdict(int)
    monthly_total_spent = 0
    prev_month_total_spent = 0
    days_in_month = set()

    for t in transactions:
        transaction_month = parse_date_string(t["date"]).strftime("%Y-%m")
        if t["type"] == "expense":
            if transaction_month == current_month:
                monthly_expenses[t["category"]] += t["amount"]
                monthly_total_spent += t["amount"]
                days_in_month.add(t["date"])
            elif transaction_month == prev_month:
                prev_month_total_spent += t["amount"]
    
    if not monthly_expenses:
        return None

    # Calculate MoM change
    if prev_month_total_spent > 0:
        mom_change = ((monthly_total_spent - prev_month_total_spent) / prev_month_total_spent) * 100
    else:
        mom_change = float('inf') if monthly_total_spent > 0 else 0

    category_breakdown = [{"Category": cat, "Amount": amt / 100} for cat, amt in monthly_expenses.items()]
    top_categories = [{"Category": cat, "Amount": amt / 100} for cat, amt in sorted(monthly_expenses.items(), key=lambda item: item[1], reverse=True)[:3]]
    avg_daily_expense = (monthly_total_spent / len(days_in_month)) / 100 if len(days_in_month) > 0 else 0

    return {
        "category_breakdown": category_breakdown,
        "total_spent": monthly_total_spent / 100,
        "top_categories": top_categories,
        "avg_daily_expense": avg_daily_expense,
        "mom_change": mom_change,
    }

def get_income_analysis():
    """Provides insights into income patterns."""
    transactions, _ = _get_transactions_and_budgets()
    current_month = datetime.now().strftime("%Y-%m")
    monthly_income_by_source = defaultdict(int)
    monthly_total_income = 0

    for t in transactions:
        if parse_date_string(t["date"]).strftime("%Y-%m") == current_month and t["type"] == "income":
            monthly_income_by_source[t["category"]] += t["amount"]
            monthly_total_income += t["amount"]
    
    if not monthly_income_by_source:
        return None

    source_breakdown = [{"Source": src, "Amount": amt / 100} for src, amt in monthly_income_by_source.items()]
    
    return {
        "source_breakdown": source_breakdown,
        "total_income": monthly_total_income / 100,
    }

def get_savings_analysis():
    """Provides insights into savings patterns and progress."""
    transactions, _ = _get_transactions_and_budgets()
    current_month = datetime.now().strftime("%Y-%m")
    total_income = 0
    total_expenses = 0

    for t in transactions:
        if parse_date_string(t["date"]).strftime("%Y-%m") == current_month:
            if t["type"] == "income":
                total_income += t["amount"]
            elif t["type"] == "expense":
                total_expenses += t["amount"]
    
    savings_total = total_income - total_expenses
    savings_rate = (savings_total / total_income * 100) if total_income > 0 else 0

    return {
        "total_income": total_income / 100,
        "total_expenses": total_expenses / 100,
        "savings_total": savings_total / 100,
        "savings_rate": savings_rate,
    }

def get_financial_health_score():
    """Calculates and displays the financial health score."""
    transactions, budgets_data = _get_transactions_and_budgets()
    current_month = datetime.now().strftime("%Y-%m")
    total_income = 0
    total_expenses = 0
    spent_this_month = defaultdict(int)

    for t in transactions:
        if parse_date_string(t["date"]).strftime("%Y-%m") == current_month:
            if t["type"] == "income":
                total_income += t["amount"]
            elif t["type"] == "expense":
                total_expenses += t["amount"]
                spent_this_month[t["category"]] += t["amount"]

    # 1. Savings Rate (30 points)
    savings_total = total_income - total_expenses
    savings_rate = (savings_total / total_income * 100) if total_income > 0 else 0
    savings_points = 0
    if savings_rate >= 20:
        savings_points = 30
    elif savings_rate >= 10:
        savings_points = 20
    elif savings_rate > 0:
        savings_points = 10
    
    # 2. Budget Adherence (25 points)
    budget_adherence_points = 25
    if budgets_data:
        for category, budget_amount in budgets_data.items():
            spent = spent_this_month.get(category, 0)
            if budget_amount > 0 and spent > budget_amount:
                budget_adherence_points -= 5
        if budget_adherence_points < 0: budget_adherence_points = 0
    else:
        budget_adherence_points = 0

    # 3. Income vs Expense (25 points)
    income_vs_expense_points = 0
    if total_income > total_expenses:
        income_vs_expense_points = 25
    elif total_income == total_expenses:
        income_vs_expense_points = 15
    elif total_income < total_expenses and savings_total >= -total_income * 0.1:
        income_vs_expense_points = 10

    # 4. Debt Management (20 points) - Placeholder
    debt_management_points = 0

    total_score = savings_points + budget_adherence_points + income_vs_expense_points + debt_management_points
    interpretation = "Poor"
    if total_score >= 80: interpretation = "Excellent"
    elif total_score >= 60: interpretation = "Good"
    elif total_score >= 40: interpretation = "Fair"

    return {
        "score": total_score,
        "interpretation": interpretation,
        "breakdown": {
            "Savings Rate": savings_points,
            "Budget Adherence": budget_adherence_points,
            "Income vs Expense": income_vs_expense_points,
            "Debt Management": debt_management_points,
        }
    }

def get_monthly_report():
    """Generates and displays a comprehensive monthly report."""
    transactions, budgets_data = _get_transactions_and_budgets()
    current_month = datetime.now().strftime("%Y-%m")
    monthly_transactions = [t for t in transactions if parse_date_string(t["date"]).strftime("%Y-%m") == current_month]

    # Income Summary
    total_income = sum(t["amount"] for t in monthly_transactions if t["type"] == "income")
    income_by_source = defaultdict(int)
    for t in monthly_transactions:
        if t["type"] == "income":
            income_by_source[t["category"]] += t["amount"]

    # Expense Summary
    total_expenses = sum(t["amount"] for t in monthly_transactions if t["type"] == "expense")
    expenses_by_category = defaultdict(int)
    for t in monthly_transactions:
        if t["type"] == "expense":
            expenses_by_category[t["category"]] += t["amount"]

    # Budget Status
    budget_status_list = []
    for category, budget_amount in budgets_data.items():
        spent = expenses_by_category.get(category, 0)
        remaining = budget_amount - spent
        status_text = "Under"
        if budget_amount > 0 and (spent / budget_amount * 100) >= 100:
            status_text = "Over"
        elif budget_amount > 0 and (spent / budget_amount * 100) >= 70:
            status_text = "Warning"
        budget_status_list.append({"Category": category, "Budget": budget_amount/100, "Spent": spent/100, "Remaining": remaining/100, "Status": status_text})

    # Top 5 Transactions
    top_5_transactions = sorted(monthly_transactions, key=lambda x: x["amount"], reverse=True)[:5]

    return {
        "income_summary": {"total_income": total_income/100, "by_source": [{"Source": src, "Amount": amt/100} for src, amt in income_by_source.items()]},
        "expense_summary": {"total_expenses": total_expenses/100, "by_category": [{"Category": cat, "Amount": amt/100} for cat, amt in expenses_by_category.items()]},
        "budget_status": budget_status_list,
        "top_5_transactions": [{"Date": t["date"], "Type": t["type"], "Category": t["category"], "Description": t["description"], "Amount": t["amount"]/100} for t in top_5_transactions],
    }

def process_income_breakdown(income_data):

    """

    Processes income data to extract source and amount breakdowns using list comprehensions.

    This function demonstrates the correct way to access 'source_breakdown' from 'income_data'.

    """

    if income_data and "source_breakdown" in income_data:

        x = [item["Source"] for item in income_data["source_breakdown"]]

        y = [item["Amount"] for item in income_data["source_breakdown"]]

        return {"sources": x, "amounts": y}

    return None





def get_spending_vs_income_analysis():

    """Provides a comparative analysis of spending vs. income for the current month."""

    transactions, _ = _get_transactions_and_budgets()

    now = datetime.now()

    current_month = now.strftime("%Y-%m")



    total_income = 0

    total_spending = 0



    for t in transactions:

        transaction_month = parse_date_string(t["date"]).strftime("%Y-%m")

        if transaction_month == current_month:

            if t["type"] == "income":

                total_income += t["amount"]

            elif t["type"] == "expense":

                total_spending += t["amount"]



    if total_income == 0:

        ratio = float('inf') if total_spending > 0 else 0

    else:

        ratio = (total_spending / total_income) * 100



    return {

        "total_income": total_income / 100,

        "total_spending": total_spending / 100,

        "ratio": ratio,

    }
