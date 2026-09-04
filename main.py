from expense_manager import ExpenseManager


def display_menu():

    print("\n")
    print("=" * 50)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 50)

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Category Summary")
    print("5. Search by Category")
    print("6. Delete Expense")
    print("7. Exit")

    print("=" * 50)


def get_amount():

    while True:

        try:

            amount = float(
                input("Enter amount: ₹")
            )

            if amount <= 0:

                print(
                    "Amount must be greater than 0."
                )

                continue

            return amount

        except ValueError:

            print(
                "Please enter a valid number."
            )


def main():

    manager = ExpenseManager()

    while True:

        display_menu()

        choice = input(
            "Enter your choice: "
        )

        if choice == "1":

            print("\n--- ADD EXPENSE ---")

            amount = get_amount()

            category = input(
                "Enter category "
                "(Food/Travel/Shopping/Bills/Other): "
            ).strip()

            description = input(
                "Enter description: "
            ).strip()

            if not category or not description:

                print(
                    "\nCategory and description "
                    "cannot be empty."
                )

                continue

            manager.add_expense(
                amount,
                category,
                description
            )

        elif choice == "2":

            manager.view_expenses()

        elif choice == "3":

            manager.calculate_total()

        elif choice == "4":

            manager.category_summary()

        elif choice == "5":

            category = input(
                "Enter category to search: "
            ).strip()

            manager.search_by_category(
                category
            )

        elif choice == "6":

            try:

                expense_id = int(
                    input(
                        "Enter expense ID to delete: "
                    )
                )

                manager.delete_expense(
                    expense_id
                )

            except ValueError:

                print(
                    "Please enter a valid ID."
                )

        elif choice == "7":

            print(
                "\nThank you for using "
                "Personal Expense Tracker!"
            )

            break

        else:

            print(
                "\nInvalid choice. "
                "Please try again."
            )


if __name__ == "__main__":
    main()