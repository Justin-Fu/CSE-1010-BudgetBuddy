# --------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy
# budget_buddy_gui.py

# 2026-11-15

# --------------------

# Imports Tkinter
import tkinter as tk
#from tkinter import *
from tkinter import messagebox, Toplevel

# Imports classes_10.py and functions_10.py
from library import functions_budget
from library.classes_budget import Budget

# Imports os
import os

# Imports math
import math

# --------------------

# Set the window title and window geometry
root = tk.Tk()
root.title("Budget Buddy GUI")
root.geometry("1500x1000")

def calculateBudget(nameEntry, incomeEntry, expenseGroceryEntry, expenseCarEntry):

    def exitWindow():
        new_window.destroy()
        new_window.update()

    def validateIntegers(userInputValue, inputType):

        try:
            if inputType == "integer":
                integerValue = int(userInputValue)
            else:
                integerValue = float(userInputValue)

            if not math.isinf(integerValue) and not math.isnan(integerValue):
                if integerValue > 0:
                    return "Valid"
                else:
                    return f"{inputType} must be positive"
            else:
                return f"{inputType} cannot be a inf or NaN value"
        except:
            return f"Invalid {inputType}"


    validateIntegersList = [[incomeEntry, "integer"], [expenseGroceryEntry,"float"], [expenseCarEntry, "float"]]
    
    errorMessages = []
    
    for x in validateIntegersList:
        message = validateIntegers(x[0], x[1])
        errorMessages.append(message)

    numberCount = 0
    for x in errorMessages:
        if x == "Valid":
            numberCount += 1


    new_window = Toplevel(root)
    new_window.title("New Window")
    new_window.geometry("1000x900")

    if numberCount == len(errorMessages):
        tk.Label(new_window, text=f"{errorMessages}").pack(pady=5)
        tk.Label(new_window, text=f"Hello {nameEntry} this is the budgeting assistant!").pack(pady=5)
        tk.Label(new_window, text=f"Income: ${incomeEntry}").pack(pady=5)
        tk.Label(new_window, text=f"Grocery Expenses: ${expenseGroceryEntry}").pack(pady=5)
        tk.Label(new_window, text=f"Car Expenses: ${expenseCarEntry}").pack(pady=5)
    else:
        tk.Label(new_window, text="ERROR").pack(pady=5)
        tk.Label(new_window, text=f"Income: {errorMessages[0]}").pack(pady=5)
        tk.Label(new_window, text=f"Grocery Expenses: {errorMessages[1]}").pack(pady=5)
        tk.Label(new_window, text=f"Car Expenses: {errorMessages[2]}").pack(pady=5)


    tk.Button(new_window, text="Close", command=lambda: exitWindow()).pack(pady=10)



# -----

# Label
tk.Label(root, text="This is a budget processing system").pack(pady=10)

# -----

# Name Entry
tk.Label(root, text="Enter your name:").pack(pady=5)
nameEntry = tk.Entry(root)
nameEntry.pack(pady=5)

# -----

# Income Entry
tk.Label(root, text="Enter Income:").pack(pady=5)
incomeEntry = tk.Entry(root)
incomeEntry.pack(pady=5)

# -----

# Expenses Entry
tk.Label(root, text="Grocery Expenses:").pack(pady=5)
expenseGroceryEntry = tk.Entry(root)
expenseGroceryEntry.pack(pady=5)

tk.Label(root, text="Car Expenses:").pack(pady=5)
expenseCarEntry = tk.Entry(root)
expenseCarEntry.pack(pady=5)

# -----

# Creates the Budget by calling the function calculateBudget()
tk.Button(root, text="Create Budget", command=lambda: calculateBudget(nameEntry.get(), incomeEntry.get(), expenseGroceryEntry.get(), expenseCarEntry.get())).pack(pady=10)

# -----

# Starts the Budget Buddy Window
root.mainloop()

# --------------------
