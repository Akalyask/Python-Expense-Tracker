def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    with open("expenses.txt", "a") as file:
        file.write(f"{name},{amount}\n")

    print("Expense added successfully!")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        if not expenses:
            print("No expenses found.")
            return

        total = 0

        print("\n--- All Expenses ---")

        for expense in expenses:
            name, amount = expense.strip().split(",")
            amount = float(amount)

            print(f"{name} : ₹{amount:.2f}")
            total += amount

        print(f"Total Expense: ₹{total:.2f}")

    except FileNotFoundError:
        print("No expenses found.")


def highest_expense():
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        if not expenses:
            print("No expenses found.")
            return

        highest_name = ""
        highest_amount = 0

        for expense in expenses:
            name, amount = expense.strip().split(",")
            amount = float(amount)

            if amount > highest_amount:
                highest_amount = amount
                highest_name = name

        print(f"\nHighest Expense: {highest_name}")
        print(f"Amount: ₹{highest_amount:.2f}")

    except FileNotFoundError:
        print("No expenses found.")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Highest Expense")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            highest_expense()

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()