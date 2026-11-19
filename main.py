# --------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy
# main.py

# 2026-11-15

# --------------------

# Imports Tkinter
import tkinter as tk
from tkinter import *
from tkinter import messagebox, Toplevel, ttk

# Imports classes_10.py and functions_10.py
from library import functions_budget
from library.classes_budget import Budget

# Imports os
import os

# Imports math
import math

# --------------------

global data
data = {}

class BudgetBuddyGUI(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Budget Buddy GUI")
        self.geometry("1500x1000")
        
        
        self.initialPage = ttk.Frame(self)
        tk.Label(self.initialPage, text="Budget Buddy GUI Project").pack(pady=20)
        tk.Label(self.initialPage, text="Justin Fu, Dylan Butler, Claire Liao").pack(pady=20)
        tk.Button(self.initialPage, text="Start", command=self.goNextPage).pack(pady=20)
        self.initialPage.pack()
    
    def goNextPage(self):
        self.initialPage.pack_forget()
        self.nextPage = InitialPage(self)
        self.nextPage.pack()


class InitialPage(tk.Frame):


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
        tk.Label(self, text="\nGrocery Expenses:").pack(pady=5)
        self.expenseGroceryEntry = tk.Entry(self)
        self.expenseGroceryEntry.pack(pady=5)

        tk.Label(self, text="\nCar Expenses:").pack(pady=5)
        self.expenseCarEntry = tk.Entry(self)
        self.expenseCarEntry.pack(pady=5)


        #ttk.Button(self, text="Open window", command=lambda: self.show_page(initialBudget)).pack(padx=20, pady=20)
        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Create Budget", command=self.goNextPage).pack(pady=40)

    def goNextPage(self):

        isNumbersValid, errorMessages = functions_budget.validate_numbers(self.incomeEntry.get(), self.expenseGroceryEntry.get(), self.expenseCarEntry.get())

        if isNumbersValid == True:

            data["name"] = self.nameEntry.get()
            data["income"] = self.incomeEntry.get()
            data["expenseGrocery"] = self.expenseGroceryEntry.get()
            data["expenseCar"] = self.expenseCarEntry.get()

            self.pack_forget()
            self.nextPage = InitialBudget(self.master)
            self.nextPage.pack()
        else:
            
            def exitWindow():
                error_window.destroy()

            error_window = Toplevel(self)
            error_window.title("New Window")
            error_window.geometry("1000x800")
            error_window.title("Error Message")
            tk.Label(error_window, text="\nERROR\n").pack(pady=5)
            tk.Label(error_window, text=f"\nIncome:").pack(pady=5)
            tk.Label(error_window, text=f"{self.incomeEntry.get()} - {errorMessages[0]}").pack(pady=5)
            tk.Label(error_window, text=f"\nGrocery Expenses:").pack(pady=5)
            tk.Label(error_window, text=f"{self.expenseGroceryEntry.get()} - {errorMessages[1]}").pack(pady=5)
            tk.Label(error_window, text=f"\nCar Expenses:").pack(pady=5)
            tk.Label(error_window, text=f"{self.expenseCarEntry.get()} - {errorMessages[2]}").pack(pady=5)

            tk.Label(error_window, text=f"\n").pack(pady=5)
            tk.Button(error_window, text="Close", command=exitWindow).pack(pady=10)

class InitialBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text=f"\nHello {data["name"]} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=f"\nIncome: ${data["income"]}").pack(pady=5)
        tk.Label(self, text=f"\nGrocery Expenses: ${data["expenseGrocery"]}").pack(pady=5)
        tk.Label(self, text=f"\nCar Expenses: ${data["expenseCar"]}").pack(pady=5)

        #tk.Button(self, text="Close", command=lambda: self.exitWindow).pack(pady=10)

        tk.Label(self, text="Hello World Hello World").pack(pady=5)


BudgetBuddyGUI().mainloop()
        
'''
        if isNumbersValid == True:
        
            
            error_window.geometry("1000x900")
            error_window.title("New Window")
            
            
        
        else:
        
            error_window.geometry("1000x300")
            error_window.title("Error Message")
            tk.Label(error_window, text="ERROR").pack(pady=5)
            tk.Label(error_window, text=f"Income: {errorMessages[0]}").pack(pady=5)
            tk.Label(error_window, text=f"Grocery Expenses: {errorMessages[1]}").pack(pady=5)
            tk.Label(error_window, text=f"Car Expenses: {errorMessages[2]}").pack(pady=5)


            tk.Button(error_window, text="Close", command=lambda: exitWindow()).pack(pady=10)
        pass
    
    def open_window(self):
        pass

    def calculateBudget(nameEntry, incomeEntry, expenseGroceryEntry, expenseCarEntry):
        pass
        '''




'''
    def calculateBudget(self, nameEntry, incomeEntry, expenseGroceryEntry, expenseCarEntry):
        """
        """

        def exitWindow():
            calculate_budget_window.destroy()
            calculate_budget_window.update()

        calculate_budget_window = Toplevel(self)
        calculate_budget_window.geometry("1000x900")
        calculate_budget_window.title("New Window")
        tk.Label(calculate_budget_window, text=f"Hello World").pack(pady=5)


    def initialBudget(self, nameEntry, incomeEntry, expenseGroceryEntry, expenseCarEntry):
        """

        """

        



    # -----

    # Label
    tk.Label(self, text="This is a budget processing system").pack(pady=10)

    # -----

    # Name Entry
    tk.Label(self, text="Enter your name:").pack(pady=5)
    nameEntry = tk.Entry(self)
    nameEntry.pack(pady=5)

    # -----

    # Income Entry
    tk.Label(self, text="Enter Income:").pack(pady=5)
    incomeEntry = tk.Entry(self)
    incomeEntry.pack(pady=5)

    # -----

    # Expenses Entry
    tk.Label(self, text="Grocery Expenses:").pack(pady=5)
    expenseGroceryEntry = tk.Entry(self)
    expenseGroceryEntry.pack(pady=5)

    tk.Label(self, text="Car Expenses:").pack(pady=5)
    expenseCarEntry = tk.Entry(self)
    expenseCarEntry.pack(pady=5)

    # -----

    # Creates the Budget by calling the function initialBudget()
    tk.Button(self, text="Create Budget", command=lambda: initialBudget(nameEntry.get(), incomeEntry.get(), expenseGroceryEntry.get(), expenseCarEntry.get())).pack(pady=10)

    # -----

    # Starts the Budget Buddy Window
    self.mainloop()
    '''
# --------------------
