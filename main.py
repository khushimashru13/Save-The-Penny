from piggy_tracker import ExpenseTracker

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")

def positive_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number <= 0:
                print("Amount must be greater than zero.")
                continue
            return number
        except ValueError:
            print("Invalid amount. Please enter a number.")

def main():
    print("===== SAVE THE PIGGY =====")
    tracker = ExpenseTracker("expenses.csv")
    try:
        tracker.load_expenses()
        print("Previous expenses loaded.")
    except FileNotFoundError:
        print("No previous CSV file found. Starting with an empty list.")
    except (OSError, ValueError) as error:
        print(f"Could not load CSV: {error}")

    tracker.set_budget(positive_number("Enter monthly budget: "))

    while True:
        print("\n===== SAVE THE PIGGY =====")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Summary")
        print("4. Piggy's mood")
        print("5. My badges")
        print("6. Pie chart")
        print("0. Save and exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            amount = positive_number("Enter amount: ")
            category = input("Enter category (Food/Travel/Study/Fun/Other): ").strip().title()
            if category not in CATEGORIES:
                print("Invalid category. Choose Food, Travel, Study, Fun or Other.")
                continue
            note = input("Enter note: ").strip()
            tracker.add_expense(amount, category, note)
            try:
                tracker.save_expenses()
                print("Expense added and saved.")
            except OSError as error:
                print(f"Could not save CSV: {error}")
        elif choice == "2":
            tracker.show_expenses()
        elif choice == "3":
            tracker.show_summary()
        elif choice == "4":
            print(tracker.get_piggy_message())
        elif choice == "5":
            badges = tracker.get_badges()
            print("Badges:", ", ".join(badges) if badges else "No badges earned yet.")
        elif choice == "6":
            try:
                tracker.draw_pie_chart()
                print("Pie chart saved as spending_pie_chart.png.")
            except (ImportError, OSError, ValueError) as error:
                print(f"Could not create pie chart: {error}")
        elif choice == "0":
            try:
                tracker.save_expenses()
                print("Expenses saved successfully.")
            except OSError as error:
                print(f"Could not save expenses: {error}")
            print("Piggy says: See you next month. Keep saving!")
            break
        else:
            print("Invalid choice. Please enter a number from 0 to 6.")

if __name__ == "__main__":
    main()
