# 🐷 Save the Penny – Personal Expense Tracker

## 📌 Project Introduction
Save the Penny is a Python-based Personal Expense Tracker that helps users manage their monthly budget and track daily expenses. It includes a virtual pet named Piggy that changes its mood according to the user's spending habits.

## 🎯 Problem Statement
Many people find it difficult to manage their monthly expenses and stay within their budget. This project provides a simple way to record expenses, monitor spending, and understand where money is being spent.

## 🎯 Objectives
- To manage monthly budgets.
- To record daily expenses.
- To calculate total spending and remaining balance.
- To monitor spending habits using Piggy's mood.
- To reward users with achievement badges.
- To display expenses using a pie chart.

## ✨ Features
1. **Monthly Budget:** Set a monthly spending limit.
2. **Add Expense:** Enter amount, category, and note. The date is added automatically.
3. **Show Expenses:** View all recorded expenses.
4. **Expense Summary:** Check total expenses and remaining budget.
5. **Piggy Mood:** See Piggy's mood based on budget usage.
6. **Achievement Badges:** Earn badges for recording expenses and saving money.
7. **Spending Pie Chart:** Visualize expenses by category.
8. **CSV Storage:** Save and load expense records using a CSV file.
9. **Input Validation:** Handles invalid amounts, categories, and missing files.

## 🛠️ Technologies Used
- Python
- Pandas
- Matplotlib
- CSV
- DateTime

## 📚 Python Concepts Used
- Variables and data types
- Lists and dictionaries
- Tuples
- Classes and objects
- Functions and modules
- Loops and conditional statements
- Exception handling
- File handling
- Data visualization

## 🐷 Piggy Mood System

| Budget Usage | Piggy Mood | Message |
|---|---|---|
| Below 50% | Happy | Great going! |
| 50% to below 80% | Okay | Keep an eye on it. |
| 80% to 100% | Worried | Slow down! |
| Above 100% | Broke | Piggy is empty! |

## 🏆 Achievement Badges

- **First Step:** Awarded after adding the first expense.
- **Record Keeper:** Awarded after recording 10 expenses.
- **Smart Saver:** Awarded when the user records at least 10 expenses and uses less than 80% of the budget.

## 📂 Project Structure

```text
Save-The-Penny/
│
├── main.py
├── piggy_tracker.py
├── expenses.csv
├── spending_pie_chart.png
├── README.md
│
└── Screenshots/
    ├── 01_menu.png
    ├── 02_add_expense.png
    ├── 03_show_expenses.png
    ├── 04_summary.png
    ├── 05_piggy_mood.png
    ├── 06_badges.png
    ├── 07_validation.png
    ├── 08_save_exit.png
    └── 09_pie_chart.png
```

## ▶️ How to Run the Project

**Step 1:** Install Python on your computer.

**Step 2:** Install the required libraries.

```bash
pip install pandas matplotlib
```

**Step 3:** Open the project folder in VS Code.

**Step 4:** Run the following command in the terminal.

```bash
python main.py
```

**Step 5:** Enter your monthly budget and use the menu to manage expenses.

## 📊 Output
The project displays:
- Expense records
- Total amount spent
- Remaining budget
- Piggy's mood
- Achievement badges
- Category-wise spending pie chart

## 📸 Screenshots
The `Screenshots` folder contains sample outputs of the project, including the menu, adding expenses, expense summary, Piggy's mood, badges, validation, and pie chart.

## ✅ Conclusion
Save the Penny makes expense tracking simple and interesting. It helps users manage their monthly budget, understand spending habits, and develop better saving habits with the help of a virtual pet named Piggy.

## 👩‍💻 Author
**Name:** Khushi Mashru
