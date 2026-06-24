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


def main():

    print("\nEXPENSE TRACKER")

    print("1 - Add Expense")

    choice = input("\nEnter choice: ")

    if choice == "1":

        add_expense()

    else:

        print("Invalid choice")


main()