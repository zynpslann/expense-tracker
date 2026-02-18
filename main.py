# Open files for expenses and budget data with read and write permissions
ExpensesFile = open("expenses.txt", "r+", encoding= "utf-8")
BudgetFile = open("budget.txt", "r+", encoding= "utf-8")

# Dictionaries to store budgets, expenses, and categorized expenses
budgets = {}  # Stores budget limits for each category
expenses = {}  # Stores all expense records
categories = {}  # Stores expenses grouped by category

# Function to read budget data from file
def readBudgetsFile():
    lines = BudgetFile.readlines()

    for line in lines:
        lineParts = line.split()
        categoryOfBudget = (lineParts[0]).capitalize()
        budget = int(lineParts[1])
        budgets[categoryOfBudget] = budget

# Function to read expense data from file
def readExpensesFile():
    lines = ExpensesFile.readlines()
    count = 1  # Counter for each expense record

    for line in lines:
        lineParts = line.split(' ')
        dateOfExpense = lineParts[0]
        amountOfExpense = float(lineParts[1])
        categoryOfExpense = lineParts[2].capitalize()
        descriptionOfExpense = " ".join(lineParts[3:]).capitalize().strip()
        expenses[count] = {
            "date": dateOfExpense,
            "amount": amountOfExpense,
            "category": categoryOfExpense,
            "description": descriptionOfExpense
        }
        count = count + 1  # Increment expense count

# Call functions to read data from file
readBudgetsFile()
readExpensesFile()

from datetime import datetime, date

# Function to add a new expense
def add_expense():

    # Get expense date and validate it
    expense_date = input("Please enter the expense date(Date should be in 'YYYY-MM-DD' format): ")

    try:
        user_date = datetime.strptime(expense_date, "%Y-%m-%d").date()
        today = date.today()

        if user_date > today:
            print("Invalid date! Please enter a valid date.")
            add_expense()

    except ValueError:
        print("Wrong date format used! Please try again.")
        add_expense()

    # Get expense amount and validate it
    while True:
        try:
            amount = float(input("Please enter the expense amount: "))
            if amount <= 0:
                print("Amount should be a positive number! Please try again.")
            else:
                break
        except ValueError:
            print("Amount should be a float! Please try again.")

    # Get expense category and description
    category = input("Please enter the expense category: ").capitalize()
    if category not in budgets:
        category = "Other"
    description = input("Please enter the expense description: ").capitalize()

    # Add the new expense to the dictionary
    nextCount = len(expenses) + 1
    expenses[nextCount] = {
        "date": expense_date,
        "amount": amount,
        "category": category,
        "description": description
    }
    # Save the new expense to the file
    ExpensesFile.write("\n" + str(expense_date) + " " + str(amount) + " " + category + " " + description + " ")
    print("\n" + "Expense is added successfully!")

# Function to view all expenses or grouped by category
def view_expenses():
    option = input(
        "\na-All Expenses\nb-Grouped by Category\nChoose an option:").lower()
    if (option == "a"):
        print()
        for expense in expenses:
            print(str(expenses[expense]["date"]) + "\t" + str(expenses[expense]["amount"]) + "\t" + expenses[expense]["category"] + "\t" + expenses[expense]["description"])
    elif (option == "b"):
        for expense in expenses:
            category = expenses[expense]["category"]
            if category not in categories:
                categories[category] = []
            categories[category].append(expenses[expense])
        for category in categories:
            print("\n", category)
            for expense in categories[category]:
                print(str(expense["date"]) + "\t" + str(expense["amount"]) + "\t" + expense["description"])

    else:
        print("\n" + "Invalid choose! Please choose a valid option.")
        view_expenses()

# Function to display a bar chart using Turtle graphics
import turtle
category_totals = {}

def bar_chart():
    t = turtle.Turtle()
    wn = turtle.Screen()
    width = 160
    wn.setworldcoordinates(-1200, -1200, 1200, 1200)
    t.penup()
    t.goto(-1150, -1150)
    t.speed(0)

    # Calculate total spending per category
    for expense in expenses:
        category = expenses[expense]["category"]
        amount = float(expenses[expense]["amount"])
        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    # Draw bar chart
    t.fillcolor("blue")
    for category in category_totals:
        t.pendown()
        t.write(category.upper(), font=("Arial", 8, "normal"))
        t.left(90)
        t.penup()
        t.forward(75)
        t.begin_fill()
        t.pendown()
        t.forward(category_totals[category])
        t.penup()
        t.forward(75)
        t.write(category_totals[category])
        t.backward(75)
        t.pendown()
        t.right(90)
        t.forward(width)
        t.right(90)
        t.forward(category_totals[category])
        t.penup()
        t.end_fill()
        t.forward(75)
        t.left(90)
        t.penup()
        t.forward(width)

    t.hideturtle()
    wn.exitonclick()

# Function to search/filter expenses
def search_filter():
    search = input("\n" + "Please enter a keyword to search(category or description): ").capitalize()
    found = False
    for expense in expenses:
        if search in expenses[expense]["category"] or search in expenses[expense]["description"]:
            print("\n" + str(expenses[expense]["date"]) + " " + str(expenses[expense]["amount"]) + " " + expenses[expense]["category"] + " " + expenses[expense]["description"])
            found = True
    if not found:
        print("\n" + "No matching expenses found.")

# Function to check budget alerts
def budget_alert():
    total_in_categories = {}
    exceeded = False
    for expense in expenses:
        total_in_categories[expenses[expense]["category"]] =total_in_categories.get(expenses[expense]["category"],0) + expenses[expense]["amount"]

    for category, total in total_in_categories.items():
        if category in budgets:
            if total > budgets[category]:
                print("\n" + "Budget alert!", category.capitalize(), "expenses exceeded the budget.")
                exceeded = True
    if not exceeded:
        print("\n" + "No expenses exceeded the budget.")

# Main menu function
def main():
    option = input(
        "\nPersonal Expense Tracker\n1-Add Expenses\n2-View Expenses\n\ta-All Expenses\n\tb-Grouped by Category\n3-Produce Bar Chart\n4-Search/Filter\n5-Budget Alerts\n6-Exit\nChoose an option: ")

    while option != "6":
        if (option == "1"):
            add_expense()
        elif (option == "2"):
            view_expenses()
        elif (option == "3"):
            bar_chart()
        elif (option == "4"):
            search_filter()
        elif (option == "5"):
            budget_alert()
        else:
            print("Invalid menu selection!")
        option = input(
            "\n1-Add Expenses\n2-View Expenses\n\ta-All Expenses\n\tb-Grouped by Category\n3-Produce Bar Chart\n4-Search/Filter\n5-Budget Alerts\n6-Exit\nChoose an option: ")

    if (option == "6"):
        print("\nExiting the program...")
        ExpensesFile.close()
        BudgetFile.close()

main()
