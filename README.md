# Personal Finance Tracker

This is a professional CLI-based personal finance system with a Streamlit dashboard, inspired by modern fintech applications. It includes transaction tracking, budgeting, analytics, a smart assistant, monthly reporting, and data export/import functionalities.

## Project Overview

This personal finance tracker is designed to provide a comprehensive solution for managing your finances. It offers a user-friendly interface to track income and expenses, set and monitor budgets, gain insights into your spending patterns, and receive smart financial advice. The application is built with a modular structure, making it easy to extend and maintain.

## Tech Stack

- **Language:** Python 3.11+
- **CLI Framework:** Questionary
- **Terminal UI:** Rich
- **Dashboard:** Streamlit
- **Storage:** Plain text files
- **Packaging:** UV

## Features

- **Transaction Management:** Track income and expenses, list transactions with filters, and view your monthly balance.
- **Budget Management:** Set monthly budgets for different categories and monitor your spending against them.
- **Analytics Engine:** Get detailed insights into your spending, income, and savings. It also includes a financial health score and a monthly report.
- **Smart Financial Assistant:** Receive smart recommendations, spending alerts, and savings opportunities.
- **Data Management & Export:** Export your transaction data to CSV or JSON format, import data from a CSV file, and create backups of your financial data.
- **Streamlit Dashboard:** A simple and intuitive dashboard to visualize your financial data.

## How to recreate this app using Gemini-CLI

You can use the Gemini-CLI to recreate this application. Here are the commands you can use:

1. **Setup the project structure:**
   ```bash
   mkdir finance-tracker
   cd finance-tracker
   touch main.py GEMINI.md README.md pyproject.toml uv.lock
   mkdir -p database/backups features/analytics features/budgets features/data_management features/smart_assistant features/transactions
   touch database/budgets.txt database/transactions.txt
   touch features/__init__.py features/analytics/__init__.py features/analytics/analytics.py features/budgets/__init__.py features/budgets/budgets.py features/data_management/__init__.py features/data_management/data_management.py features/smart_assistant/__init__.py features/smart_assistant/smart_assistant.py features/transactions/__init__.py features/transactions/transactions.py
   ```

2. **Populate `GEMINI.md`:**
   Copy the content of the `GEMINI.md` file from this project and paste it into your `GEMINI.md` file. This file contains the master specification for the entire project.

3. **Populate `pyproject.toml`:**
   ```toml
   [project]
   name = "finance-tracker"
   version = "0.1.0"
   description = "A personal finance tracker"
   readme = "README.md"
   requires-python = ">=3.11"
   dependencies = [
       "questionary>=2.0.1",
       "rich>=13.4.2",
       "streamlit>=1.24.0",
   ]
   ```

4. **Tell Gemini to implement the features:**
   You can now use Gemini to implement the features based on the `GEMINI.md` specification. For example, you can give the following prompts to Gemini:

   - "Implement the transaction management feature as specified in `GEMINI.md`. Write the code in `features/transactions/transactions.py`."
   - "Implement the budget management feature as specified in `GEMINI.md`. Write the code in `features/budgets/budgets.py`."
   - "Implement the analytics engine as specified in `GEMINI.md`. Write the code in `features/analytics/analytics.py`."
   - "Implement the smart financial assistant as specified in `GEMINI.md`. Write the code in `features/smart_assistant/smart_assistant.py`."
   - "Implement the data management and export feature as specified in `GEMINI.md`. Write the code in `features/data_management/data_management.py`."
   - "Implement the Streamlit dashboard as specified in `GEMINI.md`. Write the code in `main.py`."

   Gemini will then generate the code for each feature based on the provided specifications. You might need to review and refine the generated code to ensure it meets your requirements.
# Finance-tracker-streamlit-Gemini-Cli
