import csv
from datetime import date
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")

class ExpenseTracker:
    def __init__(self, csv_file="expenses.csv"):
        self.csv_file = Path(csv_file)
        self.expenses = []  # List of dictionaries
        self.budget = 0.0

    def set_budget(self, budget):
        if float(budget) <= 0:
            raise ValueError("Monthly budget must be greater than zero.")
        self.budget = float(budget)

    def add_expense(self, amount, category, note):
        amount = float(amount)
        category = str(category).strip().title()
        if amount <= 0:
            raise ValueError("Expense amount must be greater than zero.")
        if category not in CATEGORIES:
            raise ValueError("Invalid category.")
        self.expenses.append({
            "date": date.today().isoformat(),
            "amount": round(amount, 2),
            "category": category,
            "note": str(note).strip()
        })

    def load_expenses(self):
        if not self.csv_file.exists():
            raise FileNotFoundError(self.csv_file)
        df = pd.read_csv(self.csv_file)
        required = {"date", "amount", "category", "note"}
        if not required.issubset(df.columns):
            raise ValueError("CSV is missing required columns.")
        loaded = []
        for _, row in df.iterrows():
            amount = float(row["amount"])
            category = str(row["category"]).strip().title()
            if amount <= 0 or category not in CATEGORIES:
                raise ValueError("CSV contains invalid expense data.")
            loaded.append({
                "date": str(row["date"]), "amount": amount,
                "category": category, "note": str(row["note"])
            })
        self.expenses = loaded

    def save_expenses(self):
        with self.csv_file.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "amount", "category", "note"])
            writer.writeheader()
            writer.writerows(self.expenses)

    def total_spent(self):
        return sum(item["amount"] for item in self.expenses)

    def money_left(self):
        return self.budget - self.total_spent()

    def budget_used(self):
        return (self.total_spent() / self.budget * 100) if self.budget else 0

    def get_piggy_message(self):
        used = self.budget_used()
        if used < 50:
            return "Piggy is Happy: Great going!"
        elif used < 80:
            return "Piggy is Okay: Keep an eye on it."
        elif used <= 100:
            return "Piggy is Worried: Slow down!"
        return "Piggy is Broke: Piggy is empty!"

    def get_badges(self):
        badges = []
        count = len(self.expenses)
        if count >= 1:
            badges.append("First Step")
        if count >= 10:
            badges.append("Record Keeper")
        if count >= 10 and self.budget and self.budget_used() < 80:
            badges.append("Smart Saver")
        return badges

    def show_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        print("\nDATE         AMOUNT     CATEGORY   NOTE")
        print("-" * 55)
        for item in self.expenses:
            print(f"{item['date']:<12} {item['amount']:<10.2f} {item['category']:<10} {item['note']}")

    def show_summary(self):
        print(f"Total spent : {self.total_spent():.2f}")
        print(f"Money left  : {self.money_left():.2f}")
        print(f"Budget used : {self.budget_used():.0f}%")

    def draw_pie_chart(self, output_file="spending_pie_chart.png"):
        if not self.expenses:
            print("No expenses available to draw a pie chart.")
            return
        df = pd.DataFrame(self.expenses)
        totals = df.groupby("category")["amount"].sum()
        plt.figure(figsize=(7, 5))
        plt.pie(totals.values, labels=totals.index, autopct="%1.1f%%", startangle=90)
        plt.title("Monthly Spending by Category")
        plt.tight_layout()
        plt.savefig(output_file, dpi=150)
        plt.close()
