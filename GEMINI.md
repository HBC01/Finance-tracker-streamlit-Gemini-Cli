Master Specification — Personal Finance Tracker (CLI + Analytics + Smart Assistant + Dashboard)

This document defines all engineering instructions for the entire Finance Tracker ecosystem.
Use this as the single source of truth when implementing features.


---

1. Project Overview

A professional CLI-based personal finance system inspired by fintech apps.
Includes: transaction tracking, budgeting, analytics, smart assistant, monthly reporting, data export/import, and a simple Streamlit dashboard.


---

2. Tech Stack

Component	Technology

Language	Python 3.11+
CLI Framework	Questionary
Terminal UI	Rich
Storage	Plain text files
Packaging	UV
Dashboard	Streamlit



---

3. Project Structure

finance-tracker/
│── main.py                     # CLI entrypoint
│── GEMINI.md                   # MASTER specification file
│
├── database/
│   ├── transactions.txt        # All transactions
│   └── budgets.txt             # Monthly budgets
│
└── features/
    ├── transactions/
    │   └── transactions.py
    │
    ├── budgets/
    │   └── budgets.py
    │
    ├── analytics/
    │   └── analytics.py
    │
    ├── smart-assistant/
    │   └── smart_assistant.py
    │
    └── data-management/
        └── data_management.py


---

4. Money Handling Standard

> Store all money values as integer paisa/cents. Never use floats.



Example:

amount_paisa = 1250     # Rs 12.50 stored as integer
amount_display = amount_paisa / 100


---

5. Categories

Expenses

Food, Transport, Shopping, Bills, Entertainment, Health, Other

Income

Salary, Freelance, Business, Investment, Gift, Other


---

6. CLI Interaction Standards

Use Questionary for selections and inputs.
Use Rich for all output formatting:

Tables

Panels

Colors

Progress Bars



---

7. Transaction Management — Full Specification

Goal

Track income, expenses, list, filter, and compute totals.


---

Features

1. Add Expense

Flow:

1. Amount → validate → convert to paisa


2. Category select


3. Description


4. Date (default: today)


5. Save to transactions.txt




---

2. Add Income

Same process with income categories.


---

3. List Transactions

Rich table with:

Date

Type

Category

Description

Amount


Color rules:

Expense → Red

Income → Green


Filters:

Last 7 days

Only expenses

Only income


Sort: descending by date.


---

4. Balance Command

Show for current month:

Total income

Total expenses

Net balance

Color-coded: red if negative, green if positive



---

Success Criteria

✔ Add transactions
✔ Filters
✔ Accurate integer math
✔ Rich-powered output


---

8. Budget Management — Full Specification

Goal

Assign monthly budgets per category and track usage.


---

Set Budget

Select category

Enter monthly budget (paisa)

Save to budgets.txt



---

Budget Status Display

Include:

Budget

Spent

Remaining

Utilization %

Status

Progress bar


Color:

% Used	Color

<70%	Green
70–99%	Yellow
≥100%	Red



---

Budget Summary

Total budget

Total spent

Remaining

Over-budget categories

Recommendations



---

Success Criteria

✔ Per-category budgets
✔ Utilization %
✔ Progress bars
✔ Monthly reset


---

9. Analytics Engine — Full Specification

Goal

Provide insights, patterns, financial scoring, and trends.


---

Spending Analysis

Category breakdown (ASCII pie chart)

Top 3 categories

Avg daily expense

Month-to-month comparison

Up/Down trends



---

Income Analysis

Source-based income

Monthly income

Last month comparison

Stability score



---

Savings Analysis

Savings total

Savings rate

Trend across 3 months

Savings goal progress



---

Financial Health Score (0–100)

Weights:

Factor	Points

Savings Rate	30
Budget Adherence	25
Income vs Expense	25
Debt Management	20


Output:

Score

Interpretation

Breakdown

Recommendations



---

Monthly Report

Includes:

Income summary

Expense summary

Budgets

Spending patterns

Trends

Top 5 transactions

Next month projection



---

Success Criteria

✔ Analytics & trends
✔ Health score
✔ Monthly report


---

10. SMART FINANCIAL ASSISTANT — FULL SPECIFICATION

> This section is exactly what you asked to include fully.
Now fully included inside the master GEMINI.md as requested.




---

Smart Financial Assistant

Today’s Goal

Add intelligent recommendations and proactive alerts like modern fintech apps.


---

Learning Focus

Rule-based recommendations

Alert triggers

Pattern recognition

Financial advice generation



---

Fintech Concepts

Smart Alerts – context-aware notifications

Spending Alerts – unusual spending detection

Budget Alerts – when nearing limits

Savings Opportunities – ways to save

Financial Tips – behavior-based advice



---

Features To Build


---

1. Daily Financial Check

Should show:

Today’s spending

Remaining daily budget

Alerts

Quick tip


Example included:

Overspending alerts

Large transaction alerts

Daily tip



---

2. Smart Recommendations

Examples:

“Reduce Shopping by 20%”

“Try 50/30/20 rule”

“Build 3-month emergency fund”

“Set budgets to stay in control”

“Increase savings goal”



---

3. Spending Alerts System

Types:

Budget 80% warning

Large transaction

Unusual category spike

Bill reminders

Savings milestones



---

4. Savings Opportunities

Show:

Cuttable categories

Estimated monthly savings

Category comparison

“What-if” simulations



---

Goals Management

Support:

Emergency fund

Savings target

Debt payoff


Show:

Progress bars

Expected completion date



---

Success Criteria

✔ Daily check
✔ Alerts
✔ Recommendations
✔ Savings opportunities
✔ Goal tracking
✔ Actionable insights


---

11. DATA MANAGEMENT & EXPORT — FULL SPECIFICATION

> This section is also fully included as requested.




---

Data Management & Export

Today’s Goal

Professional-grade export, import, backup, and validation tools.


---

Learning Focus

CSV/JSON exports

Import validation

Backup & restore

Data integrity tools



---

Fintech Concepts

Data Export

Data Portability

Audit Trail

Data Backup



---

Features To Build


---

1. Export Transactions

Formats:

CSV

JSON

PDF (future)



---

2. Export Monthly Report (Repeated Section Removed)

Include in JSON:

All transactions

Budgets

Analytics

Health score

Recommendations



---

3. Import Transactions

Must:

Validate CSV

Detect duplicates

Ask confirmation

Show import summary



---

4. Backup System

Features:

Timestamped backup

Compress

Save to /backups/

Keep only last 10 backups



---

5. Data Validation

Check:

Corrupt entries

Missing fields

Wrong formats

Calculation inconsistencies
Fix when possible.



---

Success Criteria

✔ CSV export
✔ JSON export
✔ Full monthly report export
✔ CSV import
✔ Backup system
✔ Restore working
✔ Validation catches issues


---

12. Streamlit Dashboard — Final Polish

Must Display

Balance

Budget progress bars

Recent transactions



---

Styling

Card UI

1200px centered layout

Clean fonts

Responsive



---

13. Complete Success Criteria (All Modules)

✔ Accurate money math (integer-based)
✔ Professional CLI UX
✔ Budgets with alerts
✔ Analytics + scoring
✔ Smart assistant
✔ Data export/import
✔ Backups
✔ Streamlit dashboard
