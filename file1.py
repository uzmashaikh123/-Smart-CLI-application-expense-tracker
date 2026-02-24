def add_expense(self):
        try:
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            month = input("Enter month (e.g., January): ")

            expense = {
                "amount": amount,
                "category": category,
                "month": month
            }

            self.expenses.append(expense)
            self.save_to_file()
            print("Expense added successfully!\n")

        except ValueError:
            print("Invalid amount! Please enter a number.\n")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found.\n")
            return

        for i, expense in enumerate(self.expenses, start=1):
            print(f"{i}. {expense['amount']} - {expense['category']} - {expense['month']}")
        print()

    def calculate_monthly_total(self):
        month = input("Enter month: ")
        total = sum(e["amount"] for e in self.expenses if e["month"].lower() == month.lower())
        print(f"Total expenses for {month}: {total}\n")

    def category_summary(self):
        summary = {}
        for expense in self.expenses:
            category = expense["category"]
            summary[category] = summary.get(category, 0) + expense["amount"]

        for category, total in summary.items():
            print(f"{category}: {total}")
        print()

    def save_to_file(self):
        try:
            with open(self.filename, "w") as file:
                json.dump(self.expenses, file)
        except Exception as e:
            print("Error saving file:", e)

    def load_from_file(self):
        try:
            with open(self.filename, "r") as file:
                self.expenses = json.load(file)
        except FileNotFoundError:
            self.expenses = []
        except json.JSONDecodeError:
            self.expenses = []

def main():
    tracker = ExpenseTracker()

    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Total")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.calculate_monthly_total()
        elif choice == "4":
            tracker.category_summary()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()