from datetime import datetime, timedelta

EXPENSE_CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Entertainment",
    "Health",
    "Other",
]

INCOME_CATEGORIES = [
    "Salary",
    "Freelance",
    "Business",
    "Investment",
    "Gift",
    "Other",
]

def add_expense(amount, category, description):
    """
    Adds an expense to the transactions.txt file.
    """
    try:
        amount_paisa = int(float(amount) * 100)
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("database/transactions.txt", "a") as f:
            f.write(f"{date},expense,{category},{description},{amount_paisa}\n")
        return True
    except (ValueError, Exception):
        return False

def add_income(amount, category, description):
    """
    Adds an income to the transactions.txt file.
    """
    try:
        amount_paisa = int(float(amount) * 100)
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("database/transactions.txt", "a") as f:
            f.write(f"{date},income,{category},{description},{amount_paisa}\n")
        return True
    except (ValueError, Exception):
        return False

def parse_date_string(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return datetime.strptime(date_str, "%Y-%m-%d")

def get_transactions():
    """
    Reads all transactions from the transactions.txt file.
    """
    transactions_with_index = []
    try:
        with open("database/transactions.txt", "r") as f:
            lines = f.readlines()
        for i, line in enumerate(lines):
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) == 5:
                transactions_with_index.append((i, parts))
    except FileNotFoundError:
        return []
    return transactions_with_index
    

def list_transactions(filter_choice="All"):
    """
    Lists all transactions from the transactions.txt file.
    """
    try:
        with open("database/transactions.txt", "r") as f:
            lines = f.readlines()

        if not lines:
            return []

        valid_lines = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) == 5:
                valid_lines.append(parts)

        if not valid_lines:
            return []

        # Apply filters
        if filter_choice == "Last 7 days":
            seven_days_ago = datetime.now() - timedelta(days=7)
            valid_lines = [line for line in valid_lines if parse_date_string(line[0]) >= seven_days_ago]
        elif filter_choice == "Only expenses":
            valid_lines = [line for line in valid_lines if line[1] == "expense"]
        elif filter_choice == "Only income":
            valid_lines = [line for line in valid_lines if line[1] == "income"]

        if not valid_lines:
            return []

        valid_lines.sort(key=lambda x: parse_date_string(x[0]), reverse=True)

        return valid_lines

    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"An error occurred in list_transactions: {e}")
        return []

def delete_transaction(transaction_index):
    """
    Deletes a specific transaction from the transactions.txt file.
    """
    try:
        with open("database/transactions.txt", "r") as f:
            lines = f.readlines()

        if not lines:
            return False

        with open("database/transactions.txt", "w") as f:
            for i, line in enumerate(lines):
                if i != transaction_index:
                    f.write(line)
        return True

    except FileNotFoundError:
        return False
    except Exception as e:
        print(f"An error occurred in delete_transaction: {e}")
        return False

def delete_all_transactions():
    """
    Deletes all transactions from the transactions.txt file.
    """
    try:
        with open("database/transactions.txt", "w") as f:
            f.write("")
        return True
    except Exception as e:
        print(f"An error occurred in delete_all_transactions: {e}")
        return False

def get_balance():
    """
    Calculates the balance for the current month.
    """
    try:
        with open("database/transactions.txt", "r") as f:
            lines = f.readlines()

        current_month = datetime.now().strftime("%Y-%m")
        total_income = 0
        total_expense = 0

        for line in lines:
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) == 5:
                date, type, _, _, amount = parts
                if parse_date_string(date).strftime("%Y-%m") == current_month:
                    amount_paisa = int(amount)
                    if type == "income":
                        total_income += amount_paisa
                    elif type == "expense":
                        total_expense += amount_paisa

        net_balance = total_income - total_expense
        
        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "net_balance": net_balance,
        }

    except FileNotFoundError:
        return {
            "total_income": 0,
            "total_expense": 0,
            "net_balance": 0,
        }
    except Exception as e:
        print(f"An error occurred in get_balance: {e}")
        return {
            "total_income": 0,
            "total_expense": 0,
            "net_balance": 0,
        }
