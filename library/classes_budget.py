# --------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy Part A
# classes_budget.py

# 2026-11-15

# --------------------

# Import the functions from functions_budget.py
from . import functions_budget

# ----------

# Budget Class
class Budget:

    def __init__(self, expense_type="None"):
        self.expenseType = expense_type
        #self.expensesList = []
        #self.typeList = []
        self.expensesData = {}

    # --------------------

    def add_expenses(self):

        num_expenses = functions_budget.getUserInput(f"Enter Number of {self.expenseType} Expenses: ", "integer")
        print()
    
        for x in range(num_expenses):
            
            type, expense = functions_budget.getUserInputSplitString(f"Enter {self.expenseType} Expense {x+1:02d}, in format \"Type Cost\": ")
            print()

            self.expensesData[type] = expense
            #self.typeList.append(type)
            #self.expensesList.append(expense)

    # --------------------
    
    def get_expenses(self):
        
        totalExpenses = sum(self.expensesData.values())
        print(f"Total {self.expenseType} Expenses is: ${totalExpenses:.2f}")
        return totalExpenses

    def get_expenses_data(self):
        return self.expensesData

    # --------------------

    def get_expense_details(self):
        """
        The purpose of this method is to print out
        the Expense Details for each expense type
        and cost in the Budget class

        """

        print()
        print(f"Expense Details for {self.expenseType}:")
        print("\n-----")

        for x, y in enumerate(self.expensesData):

            expenseKey = self.get_expense_keys()

            print(f"Expense {x+1:02d}:")
            print(f"\t{expenseKey[x]}")
            print(f"\t${self.expensesData[y]:.2f}")
            print("-----")

        print()

    def get_expense_keys(self):
        return list(self.expensesData.keys())
    
    # --------------------
    def write_to_file(self):
        """
        The purpose of this method is to print out the expenses data onto a file
        
        """

        with open("expenses_data.txt", "a") as expensesDataFile:

            expensesDataFile.write(f"{self.expenseType}\n")

            for x, y in enumerate(self.expensesData):

                expenseKey = self.get_expense_keys()
                expensesDataFile.write(f"{expenseKey[x]} : ${self.expensesData[y]:.2f}\n")
            
            expensesDataFile.write("\n")

# --------------------
