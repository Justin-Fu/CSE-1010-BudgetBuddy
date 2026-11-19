# ----------------------------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy
# main.py

# 2026-11-15

# ----------------------------------------

# Imports Tkinter
import tkinter as tk
#from tkinter import *
from tkinter import messagebox, Toplevel, ttk

# Imports classes_10.py and functions_10.py
from library import functions_budget
from library.classes_budget import Budget

# Imports os
#import os

# Imports math
import math

# ----------------------------------------

# Stores the global data as a dictionary
global data
data = {}

"""
EXAMPLE JSON:

{
    name: "user name here",
    income: 12345.67,
    expenseGroceryNumber: 2,
    expenseCarNumber: 2,
    Grocery: {
        [milk, 10.55],
        [apples, 11.20]
    },
    Car: {
        [gas, 15.45],
        [tires, 49.37]
    }
}

"""

# ----------------------------------------

class BudgetBuddyGUI(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Budget Buddy GUI")
        self.geometry("1500x1000")
        
        
        self.initialPage = ttk.Frame(self)
        tk.Label(self.initialPage, text="Budget Buddy GUI Project").pack(pady=20)
        tk.Label(self.initialPage, text="Justin Fu, Dylan Butler, Claire Liao").pack(pady=20)
        
        tk.Button(self.initialPage, text="Start", command=self.goNextPage).pack(pady=20)
        #self.bind("<Return>", lambda event: self.goNextPage())
        
        #tk.Button(self.initialPage, text="Load from File", command=self.goNextPage).pack(pady=20)
        
        
        self.initialPage.pack()
    
    def goNextPage(self):
        self.initialPage.pack_forget()
        self.nextPage = InitialPage(self)
        self.nextPage.pack()

# ----------------------------------------

class InitialPage(tk.Frame):

    # --------------------
    
    def __init__(self, parent):
        super().__init__(parent)

        # Label
        tk.Label(self, text="\nThis is a budget processing system\n").pack(pady=10)

        # -----

        # Name Entry
        tk.Label(self, text="\nEnter your name:").pack(pady=5)
        self.nameEntry = tk.Entry(self)
        self.nameEntry.pack(pady=5)

        # -----

        # Income Entry
        tk.Label(self, text="\nEnter Income:").pack(pady=5)
        self.incomeEntry = tk.Entry(self)
        self.incomeEntry.pack(pady=5)

        # -----

        # Expenses Entry
        tk.Label(self, text="\nNumber of Grocery Expenses:").pack(pady=5)
        self.expenseGroceryNumber = tk.Entry(self)
        self.expenseGroceryNumber.pack(pady=5)

        tk.Label(self, text="\nNumber of Car Expenses:").pack(pady=5)
        self.expenseCarNumber = tk.Entry(self)
        self.expenseCarNumber.pack(pady=5)


        #ttk.Button(self, text="Open window", command=lambda: self.show_page(initialBudget)).pack(padx=20, pady=20)
        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Verify Input", command=self.goNextPage).pack(pady=40)
        #self.bind("<Return>", lambda event: self.goNextPage())

    # --------------------

    def goNextPage(self):
        """
        The purpose of this function is to validate the input.
        If the input is invalid, will launch a popup explaining the error details to the user.
        If the input is valid, then will go to the next page, class InitialBudget


        """

        isNumbersValid, errorMessages = functions_budget.validate_numbers(self.incomeEntry.get(), self.expenseGroceryNumber.get(), self.expenseCarNumber.get())

        # ----------
        # Validated Input gets added to the dictionary entries
        if isNumbersValid == True:

            data["name"] = self.nameEntry.get()
            data["income"] = int(self.incomeEntry.get())
            data["expenseGroceryNumber"] = int(self.expenseGroceryNumber.get())
            data["expenseCarNumber"] = int(self.expenseCarNumber.get())

            self.pack_forget()
            self.nextPage = InitialBudget(self.master)
            self.nextPage.pack()
        
        # ----------
        # Error Message Window Popup detailing the User Input Errors
        else:
            
            def exitWindow():
                error_window.destroy()

            error_window = Toplevel(self)
            error_window.title("Error Message")
            error_window.geometry("1000x800")

            tk.Label(error_window, text="\nERROR\n").pack(pady=5)

            tk.Label(error_window, text=f"\nIncome:").pack(pady=5)
            tk.Label(error_window, text=f"{self.incomeEntry.get()} - {errorMessages[0]}").pack(pady=5)

            tk.Label(error_window, text=f"\nNumber of Grocery Expenses:").pack(pady=5)
            tk.Label(error_window, text=f"{self.expenseGroceryNumber.get()} - {errorMessages[1]}").pack(pady=5)

            tk.Label(error_window, text=f"\nNumber of Car Expenses:").pack(pady=5)
            tk.Label(error_window, text=f"{self.expenseCarNumber.get()} - {errorMessages[2]}").pack(pady=5)

            tk.Label(error_window, text=f"\n").pack(pady=5)
            tk.Button(error_window, text="Close", command=exitWindow).pack(pady=10)
            error_window.bind("<Return>", lambda event: exitWindow())

        # ----------

# ----------------------------------------

class InitialBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text=f"\nHello {data["name"]} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=f"\nIncome: ${data["income"]}").pack(pady=5)
        tk.Label(self, text=f"\nNumber of Grocery Expenses: {data["expenseGroceryNumber"]}").pack(pady=5)
        tk.Label(self, text=f"\nNumber of Car Expenses: {data["expenseCarNumber"]}").pack(pady=5)

        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Input Grocery Expenses", command=lambda: self.inputExpenses("Grocery", data["expenseGroceryNumber"])).pack(pady=10)

        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Input Car Expenses", command=lambda: self.inputExpenses("Car", data["expenseCarNumber"])).pack(pady=10)

        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Calculate Budget", command=lambda: self.goNextPage).pack(pady=10)
        #self.master.bind("<Return>", lambda event: self.goNextPage())
    
    # ----------
    
    def inputExpenses(self, inputExpenseType, numberCount):

        expenses = []

        for x in range(numberCount):

            input_expenses_window = Toplevel(self)
            input_expenses_window.title(f"Input {inputExpenseType} {x+1:02d}")
            input_expenses_window.geometry("1000x800")

            # Expenses Entry
            tk.Label(input_expenses_window, text=f"\n{inputExpenseType} Expense {x+1:02d}").pack(pady=5)
            tk.Label(input_expenses_window, text="\nEnter an expense in format: \"Type Cost\"\n").pack(pady=5)
            
            # Focuses on the specific entry
            entry = tk.Entry(input_expenses_window)
            entry.pack(pady=5)
            entry.focus_set()

            def inputSpecificExpense(input_expenses_window=input_expenses_window, entry=entry):
                
                validInput, errorMessage, userInputType, userInputExpense= functions_budget.validate_split_string(entry.get())
                
                if validInput == True:
                    data.setdefault(inputExpenseType, []).append([userInputType, userInputExpense])
                    input_expenses_window.destroy()
                
                else:
                    def exitWindow():
                        error_window.destroy()

                    error_window = Toplevel(self)
                    error_window.title("Error Message")
                    error_window.geometry("1000x300")

                    tk.Label(error_window, text="\nERROR\n").pack(pady=5)

                    tk.Label(error_window, text=f"{errorMessage}").pack(pady=5)


                    tk.Button(error_window, text="Close", command=exitWindow).pack(pady=10)
                    error_window.bind("<Return>", lambda event: exitWindow())

            tk.Button(input_expenses_window, text=f"Submit {inputExpenseType} Expense {x+1:02d}", command=inputSpecificExpense).pack(pady=10)

            self.wait_window(input_expenses_window)

    # ----------

    def goNextPage(self):



        self.pack_forget()
        self.nextPage = CalculateBudget(self.master)
        self.nextPage.pack()

    # ----------

class InputExpenses(ttk.Frame):
    pass


# ----------------------------------------

class CalculateBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text=f"{data}").pack(pady=5)
        print(data)


    def write_to_file(self):
        """
        The purpose of this method is to print out the expenses data onto a file
        
        """

        pass

# ----------------------------------------

BudgetBuddyGUI().mainloop()

# ----------------------------------------
