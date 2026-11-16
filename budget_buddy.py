# --------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy
# budget_buddy.py

# 2026-11-15

# --------------------

# Imports functions_budget.py and classes_budget.py
from library import functions_budget
from library.classes_budget import Budget

# Imports os
import os

# --------------------

def main():

    # ----------

    # User Introduction / Name Input
    print("Hey there! This is a budget processing system")
    userName = str(input("Enter your name: "))

    # Determines the os and clears the previous prompts
    os.system("cls" if os.name == "nt" else "clear")
    print(f"Hey {userName} this is the budgeting assistant.")

    # ----------

    # Total Expenses List
    expensesTotal = []

    # Prompts for float value for income
    print()
    income = functions_budget.getUserInput("Enter Income: ", "float")
    print()

    # Expenses Types
    # expensesTypeList = ["Grocery", "Car"]

    # Prompts user to enter the number of expense categories
    expensesTypeNumber = functions_budget.getUserInput("Enter Number of Expenses Categories: ", "integer")
    print()
    
    # Prompts the user to specify each expense category
    expensesTypeList = []
    for x in range(expensesTypeNumber):
        userExpenseType = str(input("Enter an Expense Category: "))
        expensesTypeList.append(userExpenseType)
        print()
    

    # for loop is to reduce redundant code from project_8.py
    for x in expensesTypeList:
        
        expenseType = Budget(x)

        expenseType.add_expenses()

        expensesTotal.append(expenseType.get_expenses())

        expenseType.get_expense_details()
        expenseType.write_to_file()

    # ----------
    
    # Calculate the overall balance and finiancial stability
    balance = functions_budget.calc_balance(income, sum(expensesTotal))
    functions_budget.financial_status(balance)

# ----------
if __name__ == "__main__":
    main()

# ----------