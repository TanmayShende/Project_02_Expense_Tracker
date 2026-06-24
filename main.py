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


def main():

    print("\nEXPENSE TRACKER")

    print("1 - Add Expense")

    print("2 - View Expenses")

    choice = input("\nEnter choice: ")

    if choice == "1":

        add_expense()

    elif choice == "2":

        view_expenses()

    else:

        print("Invalid choice")


main()