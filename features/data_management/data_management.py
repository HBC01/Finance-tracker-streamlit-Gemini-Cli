import json
import csv
from datetime import datetime
import os
import io
from features.analytics.analytics import _get_transactions_and_budgets

def export_transactions_csv():
    """Exports transactions to a CSV string."""
    transactions, _ = _get_transactions_and_budgets()
    if not transactions:
        return None
    
    # In-memory CSV file
    from io import StringIO
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=["date", "type", "category", "description", "amount"])
    writer.writeheader()
    writer.writerows(transactions)
    
    return output.getvalue()

def export_transactions_json():
    """Exports transactions to a JSON string."""
    transactions, _ = _get_transactions_and_budgets()
    if not transactions:
        return None
    
    return json.dumps(transactions, indent=4)

def import_transactions_csv(uploaded_file):
    """Imports transactions from an uploaded CSV file."""
    try:
        existing_transactions_raw = []
        try:
            with open("database/transactions.txt", "r") as f:
                existing_transactions_raw = f.readlines()
        except FileNotFoundError:
            pass
        
        existing_transactions = {line.strip() for line in existing_transactions_raw}
        new_transactions = []
        
        # Process the uploaded file as a stream
        uploaded_file.seek(0)
        text_stream = io.TextIOWrapper(uploaded_file, encoding='utf-8')
        csv_reader = csv.reader(text_stream)
        
        try:
            header = next(csv_reader)
        except StopIteration:
            return {"error": "CSV file is empty."}
        
        if header != ["date", "type", "category", "description", "amount"]:
            return {"error": "Invalid CSV header. Please ensure the columns are in the correct order: date, type, category, description, amount."}

        for row in csv_reader:
            if len(row) == 5:
                # Basic validation for amount
                try:
                    int(row[4])
                except ValueError:
                    continue # Skip rows with invalid amount

                transaction_str = ",".join(row)
                if transaction_str not in existing_transactions:
                    new_transactions.append(transaction_str)
        
        if not new_transactions:
            return {"success": "No new transactions to import. All entries already exist."}

        with open("database/transactions.txt", "a") as f:
            for transaction_str in new_transactions:
                f.write(transaction_str + "\n")
        
        return {"success": f"{len(new_transactions)} new transactions imported successfully."}

    except UnicodeDecodeError:
        return {"error": "File encoding error. Please ensure the file is saved in UTF-8 format."}
    except Exception as e:
        return {"error": f"An unexpected error occurred: {e}"}

def create_backup():
    """Creates a backup of the current financial data."""
    try:
        backup_dir = "database/backups"
        os.makedirs(backup_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"backup_{timestamp}.json"
        backup_path = os.path.join(backup_dir, backup_filename)
        
        transactions, budgets = _get_transactions_and_budgets()
        backup_data = {
            "transactions": transactions,
            "budgets": budgets,
        }
        
        with open(backup_path, "w") as f:
            json.dump(backup_data, f, indent=4)
            
        # Clean up old backups
        all_backups = sorted(
            [os.path.join(backup_dir, f) for f in os.listdir(backup_dir) if f.endswith(".json")],
            key=os.path.getmtime,
            reverse=True,
        )
        for old_backup in all_backups[10:]:
            os.remove(old_backup)
            
        return {"success": f"Backup created at {backup_path}"}
    except Exception as e:
        return {"error": f"Failed to create backup: {e}"}

def get_backups():
    """Lists available backups."""
    backup_dir = "database/backups"
    if not os.path.exists(backup_dir):
        return []
    
    return sorted(
        [f for f in os.listdir(backup_dir) if f.endswith(".json")],
        key=lambda f: os.path.getmtime(os.path.join(backup_dir, f)),
        reverse=True,
    )

def restore_backup(backup_file):
    """Restores data from a backup file."""
    try:
        backup_path = os.path.join("database/backups", backup_file)
        with open(backup_path, "r") as f:
            backup_data = json.load(f)
        
        # Restore transactions
        with open("database/transactions.txt", "w") as f:
            for t in backup_data.get("transactions", []):
                f.write(f"{t['date']},{t['type']},{t['category']},{t['description']},{t['amount']}\n")
        
        # Restore budgets
        with open("database/budgets.txt", "w") as f:
            for category, amount in backup_data.get("budgets", {}).items():
                f.write(f"{category},{amount}\n")
        
        return {"success": f"Restored from {backup_file}"}
    except Exception as e:
        return {"error": f"Failed to restore backup: {e}"}

def reset_all_data():
    """Resets all data by clearing transactions and budgets files."""
    try:
        with open("database/transactions.txt", "w") as f:
            f.write("")
        with open("database/budgets.txt", "w") as f:
            f.write("")
        return {"success": "All data has been reset."}
    except Exception as e:
        return {"error": f"Failed to reset data: {e}"}
