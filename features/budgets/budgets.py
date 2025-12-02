from datetime import datetime
from features.transactions.transactions import EXPENSE_CATEGORIES

def parse_date_string(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return datetime.strptime(date_str, "%Y-%m-%d")

def set_budget(category, amount):
    """
    Sets a monthly budget for a selected category.
    """
    try:
        amount_paisa = int(float(amount) * 100)
        
        # Read existing budgets
        budgets = get_budgets()
        
        # Update or add new budget
        budgets[category] = amount_paisa

        # Write all budgets back to the file
        with open("database/budgets.txt", "w") as f:
            for cat, amt in budgets.items():
                f.write(f"{cat},{amt}\n")
        return True
    except (ValueError, Exception):
        return False

def get_budgets():
    """
    Reads all budgets from the budgets.txt file.
    """
    budgets = {}
    try:
        with open("database/budgets.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) == 2:
                    category, amount = parts
                    budgets[category] = int(amount)
    except FileNotFoundError:
        return {}
    return budgets

def get_budget_status():
    """
    Calculates the current budget status for all categories.
    """
    try:
        budgets = get_budgets()
        if not budgets:
            return []

        transactions = []
        with open("database/transactions.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) == 5:
                    date, type, category, _, amount = parts
                    transactions.append({"date": date, "type": type, "category": category, "amount": int(amount)})

        current_month = datetime.now().strftime("%Y-%m")
        spent_this_month = {}

        for t in transactions:
            if parse_date_string(t["date"]).strftime("%Y-%m") == current_month and t["type"] == "expense":
                spent_this_month[t["category"]] = spent_this_month.get(t["category"], 0) + t["amount"]

        budget_status_list = []
        for category, budget_amount in budgets.items():
            spent = spent_this_month.get(category, 0)
            remaining = budget_amount - spent
            utilization_percent = (spent / budget_amount * 100) if budget_amount > 0 else 0
            
            budget_status_list.append({
                "Category": category,
                "Budget": budget_amount / 100,
                "Spent": spent / 100,
                "Remaining": remaining / 100,
                "Utilization": utilization_percent,
            })
        
        return budget_status_list

    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"An error occurred in get_budget_status: {e}")
        return []

def get_budget_summary():
    """
    Calculates a summary of the overall budget, spending, and over-budget categories.
    """
    try:
        budgets = get_budgets()
        transactions = []
        with open("database/transactions.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) == 5:
                    date, type, category, _, amount = parts
                    transactions.append({"date": date, "type": type, "category": category, "amount": int(amount)})

        current_month = datetime.now().strftime("%Y-%m")
        total_budget = sum(budgets.values())
        total_spent = 0
        over_budget_categories = []

        spent_this_month = {}
        for t in transactions:
            if parse_date_string(t["date"]).strftime("%Y-%m") == current_month and t["type"] == "expense":
                spent_this_month[t["category"]] = spent_this_month.get(t["category"], 0) + t["amount"]

        for category, budget_amount in budgets.items():
            spent = spent_this_month.get(category, 0)
            total_spent += spent
            if spent > budget_amount:
                over_budget_categories.append({"Category": category, "Overspend": (spent - budget_amount) / 100})
        
        remaining_overall = total_budget - total_spent

        return {
            "Total Budget": total_budget / 100,
            "Total Spent": total_spent / 100,
            "Remaining": remaining_overall / 100,
            "Over-budget Categories": over_budget_categories,
        }

    except FileNotFoundError:
        return {
            "Total Budget": 0,
            "Total Spent": 0,
            "Remaining": 0,
            "Over-budget Categories": [],
        }

def delete_budget(category):
    """
    Deletes a budget for a selected category.
    """
    try:
        budgets = get_budgets()
        if category in budgets:
            del budgets[category]
            with open("database/budgets.txt", "w") as f:
                for cat, amt in budgets.items():
                    f.write(f"{cat},{amt}\n")
            return True
        else:
            return False
    except Exception:
        return False
