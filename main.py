import csv
from datetime import datetime


def add_expense():

    category = input("\nEnter category: ")

    amount = input("Enter amount: ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open("expenses.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([date, category, amount])

    print("Expense added successfully")


def view_expenses():

    print("\nALL EXPENSES\n")

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        for row in reader:

            print(f"{row[0]} | {row[1]} | ₹{row[2]}")

def expense_summary():

    total = 0

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            total += int(row[2])

    print(f"\nTotal Expenses: ₹{total}")

def search_expense():

    search = input("\nEnter category: ")

    found = False

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            if len(row) == 3 and row[1].lower() == search.lower():

                print(f"{row[0]} | {row[1]} | ₹{row[2]}")

                found = True

    if not found:

        print("No expenses found")

def delete_expense():

    rows = []

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        rows = list(reader)

    print()

    for i in range(1, len(rows)):

        print(
            f"{i}. {rows[i][0]} | {rows[i][1]} | ₹{rows[i][2]}"
        )

    choice = int(input("\nEnter expense number to delete: "))

    if 1 <= choice < len(rows):

        rows.pop(choice)

        with open(
            "expenses.csv",
            "w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerows(rows)

        print("Expense deleted")

    else:

        print("Invalid selection")

def main():

    while True:

        print("\nEXPENSE TRACKER")

        print("1 - Add Expense")
        print("2 - View Expenses")
        print("3 - Expense Summary")
        print("4 - Search Expense")
        print("5 - Delete Expense")
        print("6 - Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            expense_summary()

        elif choice == "4":

            search_expense()

        elif choice == "5":

            delete_expense()

        elif choice == "6":

            print("Goodbye")

            break

        else:

            print("Invalid choice")


main()