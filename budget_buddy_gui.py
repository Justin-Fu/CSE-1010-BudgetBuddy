# --------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy
# budget_buddy_gui.py

# 2026-11-15

# --------------------

# Imports Tkinter
import tkinter as tk
from tkinter import messagebox

# Imports classes_10.py and functions_10.py
from library import functions_budget
from library.classes_budget import Budget

# Imports os
import os

# --------------------

def calculateBudget():
   messagebox.showinfo("example", "example1") 


# Set the window title and window geometry
root = tk.Tk()
root.title("Budget Buddy GUI")
root.geometry("1500x1000")

# -----

# Label
tk.Label(root, text="This is a budget processing system").pack(pady=10)

# -----

# Name Entry
tk.Label(root, text="Enter your name:").pack(pady=5)
nameEntry = tk.Entry(root).pack(pady=5)

# -----

# Income Entry
tk.Label(root, text="Enter Income:").pack(pady=5)
incomeEntry = tk.Entry(root).pack(pady=5)

# -----

# Expenses Entry
tk.Label(root, text="Grocery Expenses:").pack(pady=5)
expense1Entry = tk.Entry(root).pack(pady=5)

tk.Label(root, text="Car Expenses:").pack(pady=5)
expense2Entry = tk.Entry(root).pack(pady=5)

# -----

# Creates the Budget by calling the function calculateBudget()
tk.Button(root, text="Create Budget", command=lambda: calculateBudget()).pack(pady=10)

# -----

# Starts the Budget Buddy Window
root.mainloop()

# --------------------
