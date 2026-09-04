from expense import Expense
from storage import Storage


class ExpenseManager:
    def __init__(self):
        self.storage = Storage()
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        data = self.storage.load()

        self.expenses = [
            Expense.from_dict(item)
            for item in data
        ]

    def save_expenses(self):
        self.storage.save(self.expenses)

    def generate_id(self):
        if not self.expenses:
            return 1

        return max(
            expense.id for expense in self.expenses
        ) + 1

    def add_expense(self, amount, category, description):
        expense = Expense(
            amount,
            category,
            description
        )

        expense.id = self.generate_id()

        self.expenses.append(expense)

        self.save_expenses()

        print("\nExpense added successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("\nNo expenses found.")
            return

        print("\n" + "=" * 80)
        print("ALL EXPENSES")
        print("=" * 80)

        for expense in self.expenses:
            print(
                f"ID: {expense.id} | "
                f"₹{expense.amount:.2f} | "
                f"{expense.category} | "
                f"{expense.description} | "
                f"{expense.date}"
            )

        print("=" * 80)

    def calculate_total(self):
        total = sum(
            expense.amount
            for expense in self.expenses
        )

        print(f"\nTotal expenses: ₹{total:.2f}")

    def category_summary(self):
        if not self.expenses:
            print("\nNo expenses found.")
            return

        summary = {}

        for expense in self.expenses:

            if expense.category not in summary:
                summary[expense.category] = 0

            summary[expense.category] += expense.amount

        print("\n" + "=" * 40)
        print("CATEGORY SUMMARY")
        print("=" * 40)

        for category, amount in summary.items():
            print(
                f"{category}: ₹{amount:.2f}"
            )

        print("=" * 40)

    def search_by_category(self, category):

        found = [
            expense
            for expense in self.expenses
            if expense.category.lower() == category.lower()
        ]

        if not found:
            print(
                "\nNo expenses found for this category."
            )
            return

        print(
            f"\nExpenses in category: {category}"
        )

        print("-" * 80)

        for expense in found:
            print(
                f"ID: {expense.id} | "
                f"₹{expense.amount:.2f} | "
                f"{expense.description} | "
                f"{expense.date}"
            )

    def delete_expense(self, expense_id):

        for expense in self.expenses:

            if expense.id == expense_id:

                self.expenses.remove(expense)

                self.save_expenses()

                print(
                    "\nExpense deleted successfully!"
                )

                return

        print("\nExpense ID not found.")