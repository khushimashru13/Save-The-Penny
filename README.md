# Save the Penny – Personal Expense Tracker

## Introduction
Save the Penny is a menu-driven Python expense tracker. Users set a monthly budget, record expenses and track Piggy's mood as spending changes.

## Features
- Set monthly budget and add expenses with automatic date.
- Show all expenses, total spent, money left and budget usage.
- Display Piggy's mood according to budget usage.
- Earn First Step, Record Keeper and Smart Saver badges.
- Create a category-wise pie chart.
- Save and load expenses using a CSV file.

## Technologies Used
Python 3, Pandas, Matplotlib, datetime, CSV, classes, lists, dictionaries and tuples.

## Categories
Food, Travel, Study, Fun and Other.

## Piggy Mood Rules
- Below 50%: Happy – Great going!
- 50% to below 80%: Okay – Keep an eye on it.
- 80% to 100%: Worried – Slow down!
- Above 100%: Broke – Piggy is empty!

## Badges
- First Step: Add your first expense.
- Record Keeper: Add 10 expenses.
- Smart Saver: Have 10 or more expenses and use less than 80% of the budget.

## Project Files
- `main.py` – Menu and user interaction.
- `piggy_tracker.py` – ExpenseTracker class and processing functions.
- `expenses.csv` – Sample saved expenses.
- `spending_pie_chart.png` – Sample pie chart.
- `Screenshots/` – Sample program output images.

## How to Run
Install required libraries:
```bash
pip install pandas matplotlib
```
Run:
```bash
python main.py
```
Enter a monthly budget greater than zero and select menu options. Choose 0 to save and exit.

## Conclusion
This project demonstrates Python file handling, CSV storage, OOP, lists, dictionaries, tuples, Pandas, Matplotlib and exception handling.
