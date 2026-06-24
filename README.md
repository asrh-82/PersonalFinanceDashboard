# Personal Finance Dashboard

A Python and Streamlit dashboard for tracking household income, expenses, savings, budgeting, and financial risk.

The goal is to make personal finance easier to understand through clean dashboards, monthly budget tracking, expected vs actual comparisons, forecasting, and scenario analysis.

## Features

### Current

- Streamlit app setup
- Light dashboard layout
- Reusable UI components
- Basic finance data models
- Core financial calculations

### Planned

- Welcome and setup flow
- Monthly budget input
- Expected vs actual spending comparison
- Savings and cash flow dashboard
- Expense category breakdowns
- Scenario planner
- Monte Carlo risk simulation
- Monthly financial reports

## Tech Stack

- Python
- Streamlit
- pandas
- NumPy
- Matplotlib
- uv

## Project Structure

```text
PersonalFinanceDashboard/
├── app.py
├── README.md
├── pyproject.toml
├── uv.lock
├── data/
├── src/
│   ├── calculations.py
│   ├── data_manager.py
│   └── models.py
├── ui/
│   ├── __init__.py
│   ├── components.py
│   └── layout.py
├── pages/
└── assets/