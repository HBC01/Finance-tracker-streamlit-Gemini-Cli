from datetime import datetime
from collections import defaultdict
from features.analytics.analytics import _get_transactions_and_budgets, parse_date_string

def daily_financial_check():
    """Provides a daily financial overview and tips."""
    transactions, _ = _get_transactions_and_budgets()
    today_str = datetime.now().strftime("%Y-%m-%d")
    today_spending = 0
    for t in transactions:
        if parse_date_string(t["date"]).strftime("%Y-%m-%d") == today_str and t["type"] == "expense":
            today_spending += t["amount"]

    return {
        "today_spending": today_spending / 100,
        "quick_tip": "Review your expenses regularly to find saving opportunities.",
    }

def get_smart_recommendations():
    """Provides smart financial recommendations."""
    return [
        "Reduce Shopping by 20% to boost your savings.",
        "Consider adopting the 50/30/20 rule for better financial allocation (50% needs, 30% wants, 20% savings/debt).",
        "Aim to build a 3-month emergency fund to cover unexpected expenses.",
        "Set budgets for key spending categories to gain better control over your finances.",
        "Increase your savings goal by 1-2% each month to accelerate wealth building.",
    ]

def get_spending_alerts():
    """Provides smart alerts based on spending patterns and budgets."""
    transactions, budgets_data = _get_transactions_and_budgets()
    current_month = datetime.now().strftime("%Y-%m")
    spent_this_month = defaultdict(int)
    alerts = []

    for t in transactions:
        if parse_date_string(t["date"]).strftime("%Y-%m") == current_month and t["type"] == "expense":
            spent_this_month[t["category"]] += t["amount"]
            # Large transaction alert
            if t["amount"] > 5000: # Example: transactions over 50.00
                alerts.append(f"Large Transaction Alert: {t['category']} - {t['description']} on {t['date']} for {t['amount'] / 100:.2f}")

    # Budget 80% warning
    for category, budget_amount in budgets_data.items():
        spent = spent_this_month.get(category, 0)
        if budget_amount > 0:
            utilization = (spent / budget_amount) * 100
            if utilization >= 80 and utilization < 100:
                alerts.append(f"Budget Warning: {category} is {utilization:.2f}% utilized. Remaining: {(budget_amount - spent) / 100:.2f}")
            elif utilization >= 100:
                alerts.append(f"Budget Alert: {category} is {utilization:.2f}% utilized. You are over budget by {(spent - budget_amount) / 100:.2f}")
    
    return alerts if alerts else ["No active alerts."]

def get_savings_opportunities():
    """Identifies potential savings opportunities."""
    transactions, budgets_data = _get_transactions_and_budgets()
    current_month = datetime.now().strftime("%Y-%m")
    spent_this_month = defaultdict(int)

    for t in transactions:
        if parse_date_string(t["date"]).strftime("%Y-%m") == current_month and t["type"] == "expense":
            spent_this_month[t["category"]] += t["amount"]

    opportunities = []
    for category, budget_amount in budgets_data.items():
        spent = spent_this_month.get(category, 0)
        if spent > budget_amount:
            potential_savings = spent - budget_amount
            opportunities.append(f"{category}: Spent {spent / 100:.2f}, Budget {budget_amount / 100:.2f}. Consider reducing by {potential_savings / 100:.2f}.")
    
    return opportunities if opportunities else ["No immediate savings opportunities identified based on budgets."]

def get_goals_management():
    """Manages and tracks financial goals."""
    return "Goals Management is not yet implemented."

def provide_financial_insights():
    """Analyzes spending habits and provides personalized insights."""
    transactions, _ = _get_transactions_and_budgets()
    current_month = datetime.now().strftime("%Y-%m")
    monthly_expenses = defaultdict(int)

    for t in transactions:
        if parse_date_string(t["date"]).strftime("%Y-%m") == current_month and t["type"] == "expense":
            monthly_expenses[t["category"]] += t["amount"]
    
    if not monthly_expenses:
        return ["No spending data for this month to generate insights."]

    top_categories = sorted(monthly_expenses.items(), key=lambda item: item[1], reverse=True)[:3]

    insights = []
    for category, amount in top_categories:
        if category == 'Food':
            insights.append(f"Insight: Your highest spending is on {category} (₹{amount/100:.2f}). Consider cooking at home more often to save.")
        elif category == 'Shopping':
            insights.append(f"Insight: You've spent a lot on {category} (₹{amount/100:.2f}). Try to differentiate between 'needs' and 'wants' before purchasing.")
        elif category == 'Transport':
            insights.append(f"Insight: {category} is one of your top expenses (₹{amount/100:.2f}). Consider carpooling or using public transport.")
        else:
            insights.append(f"Insight: High spending in {category} (₹{amount/100:.2f}). Look for ways to cut back in this area.")
            
    return insights