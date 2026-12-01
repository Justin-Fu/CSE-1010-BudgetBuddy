# JF
# ----------------------------------------

# Justin Fu
# Dylan Butler
# Claire Liao

# CSE-1010-807

# CSE-1010 BudgetBuddy
# main.py

# ----------------------------------------

# Imports Tkinter
import tkinter as tk
from tkinter import messagebox, Toplevel, ttk, filedialog

# Imports functions_budget.py
from library import functions_budget

# Imports math and os
import math, os

# Import json
import json, jsonschema
from jsonschema import validate
# DB
from pathlib import Path
from tempfile import NamedTemporaryFile

# Set Author Names
global creditNames
creditNames = "By: Justin Fu, Dylan Butler, Claire Liao"

# JF
# ----------------------------------------

# Example valid JSON string that this project accepts
"""

EXAMPLE JSON:

{
    "name": "user name here",
    "income": 12345.67,
    "expenseCategoryNumber": 2,
    "expenseCategoryList": ["Grocery", "Car"],
    "Grocery": {
        "milk": 10.00,
        "apples": 15.45
    },
    "Car": {
        "gas": 99.99,
        "tires": 49.37
    }
}


EXAMPLE TEXT:

Grocery
milk : $10.00
apples : $15.45

Car
gas : $99.99
tires : $49.37


"""

# ----------------------------------------

class BudgetBuddyGUI(tk.Tk):

    # --------------------
    
    def __init__(self):

        # super() is used to support multiple frames, within the same window
        super().__init__()

        # Window Title and Geometry
        self.title("Budget Buddy GUI")
        self.geometry("1500x1200")

        # Initial Frame
        self.initialPage = ttk.Frame(self)

        # Title
        tk.Label(self.initialPage, text="Budget Buddy GUI Project").pack(pady=20)

        # Title Authors
        tk.Label(self.initialPage, text=creditNames).pack(pady=20)
        
        # Start Button - when user does not want to load from an existing json file
        tk.Button(self.initialPage, text="Start New File", command=self.goNextPage).pack(pady=20)
        
        # Load Button - when user wants to load from an existing json file
        tk.Button(self.initialPage, text="Import a Json File", command=self.goLoadFile).pack(pady=20)
        
        # Testing Purposes - Skip to a specific page when testing running file
        # tk.Button(self.initialPage, text="Skip - Testing Purposes", command=self.testSkipPage).pack(pady=20)
        
        # Load Initial Page
        self.initialPage.pack()
    
    # --------------------
    
    # Go to the next page
    def goNextPage(self):

        # Removes current page
        self.initialPage.destroy()

        # Set empty global dictionary data
        global data
        data = {}

        # Setup next page
        self.nextPage = InitialPage(self)
        self.nextPage.pack()

    # --------------------

    # Get and verify JSON File input
    def goLoadFile(self):

        # Sets global dictionary data to the json file entry input
        global data
        # DB
        isValidFile, loadedData, fileName = functions_budget.validate_json_file(self.initialPage)

        # JF
        if isValidFile == True:
            # DB
            data = loadedData
            # JF
            # Removes current page
            self.initialPage.destroy()

            # Setup next page
            # DB
            self.nextPage = CalculateBudget(self, fileName)
            # JF
            self.nextPage.pack()
    
    # --------------------
    
    # Testing Purposes - Skip to a specific page when testing running file
    def testSkipPage(self):

        # Set test global dictionary data (used for testing purposes to save time)
        global data, testData
        testData = {
            "name": "user name here",
            "income": 12345.67,
            "expenseCategoryNumber": 2,
            "expenseCategoryList": ["Grocery", "Car"],
            "Grocery": {"milk": 10.00, "apples": 15.45},
            "Car": {"gas": 99.99, "tires": 49.37}
        }
        data = testData

        
        # Removes current page
        self.initialPage.destroy()

        # Setup next page - Change class entry here to skip to intended page
        self.nextPage = CalculateBudget(self)
        self.nextPage.pack()


    # --------------------

# ----------------------------------------

class InitialPage(tk.Frame):

    # --------------------
    
    def __init__(self, parent):
        super().__init__(parent)

        # Label
        tk.Label(self, text="\nThis is a budget processing system\n").pack(pady=10)
        tk.Label(self, text=creditNames).pack(pady=5)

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
        tk.Label(self, text="\nNumber of Expense Categories:\nExample: Grocery, Car == 2").pack(pady=5)
        self.expenseCategoryNumber = tk.Entry(self)
        self.expenseCategoryNumber.pack(pady=5)

        # -----
        
        # Continue Button
        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Continue", command=self.goNextPage).pack(pady=40)

    # --------------------

    def goNextPage(self):
        """
        The purpose of this method is to validate the input.
        If the input is invalid, will launch a popup explaining the error details to the user.
        If the input is valid, then will go to the next page, class InitialBudget

        """

        # Format: Tuple: (number, input type, input name)
        userNumberInputList = [(self.incomeEntry.get(), "Float", "Income Entry"), (self.expenseCategoryNumber.get(), "Integer", "Expense Category Number")]
        isNumbersValid, errorMessages = functions_budget.validate_numbers(userNumberInputList)

        # Format: Tuple: (name, "User Name")
        userStringInputList = [(self.nameEntry.get(), "User Name")]
        isStringsValid, stringErrorMessages = functions_budget.validate_strings(userStringInputList, checkSpecialKeys=False, checkforWhiteSpace=False)

        # ----------
        # if/else statement to check if the user inputs are valid
        if isNumbersValid == True and isStringsValid == True:

            # ---------- 
            # Validated Input gets added to the dictionary entries
            data["name"] = self.nameEntry.get().strip()
            data["income"] = float(self.incomeEntry.get())
            data["expenseCategoryNumber"] = int(self.expenseCategoryNumber.get())

            # ---------- 
            # Removes current page / Setup next page
            self.destroy()
            self.nextPage = InitialBudget(self.master)
            self.nextPage.pack()

            # ---------- 
        
        # ----------
        # Error Message Window Popup detailing the User Input Errors
        else:

            functions_budget.error_message_window(self, stringErrorMessages + errorMessages)

        # ----------

# ----------------------------------------

class InitialBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        # ----------
        # Initial Text

        tk.Label(self, text=f"\nHello {data['name']} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=creditNames).pack(pady=5)
        tk.Label(self, text=f"\nTotal Income: ${data['income']:.2f}").pack(pady=5)

        # ----------
        # Set empty list to temporarily store each name of the expense categories
        self.userInputExpenseCategoryListName = []

        # each expense category number has its own input entry
        for x in range(data["expenseCategoryNumber"]):
            tk.Label(self, text=f"\nEnter the name for Expense Category {x+1:02d}:").pack(pady=5)
            
            # append the entry to the list userInputExpenseCategoryListName
            y = tk.Entry(self)
            y.pack(pady=5)
            self.userInputExpenseCategoryListName.append(y)

        # ----------
        # Continue Button
        
        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Continue - Go to Budget Page", command=lambda: self.goNextPage(skipPage=True)).pack(pady=10)
        tk.Button(self, text="Continue - Add Expenses before Budget Page", command=lambda: self.goNextPage(skipPage=False)).pack(pady=10)

        

    # ----------
    
    def goNextPage(self, skipPage):

        # ----------
        # List Comprehension: Retrieves the Expense Category List from the tk.Entry when the tk.Button is pressed
        self.expenseCategoryListName = [

            # Each item is retrieved from the list self.userInputExpenseCategoryListName
            # .strip() removes whitespace before and after the string
            # .capitalize() sets the string to first character capital, other characters lowercase
            x.get().strip().capitalize()

            # for loop builds the list self.expenseCategoryListName
            for x in self.userInputExpenseCategoryListName
        ]

        # ----------
        # List Comprehension: Retrieves the expenseCategoryListName and puts it into a list for validate strings function
        self.expenseCategoryList = [

            # Each item is a tuple
            (y, f"User Expense {x+1:02d}")

            # for loop builds the list self.expenseCategoryList
            for x, y in enumerate(self.expenseCategoryListName)
        ]
        
        # ----------
        # String Validation - Strings cannot be empty and cannot be a special key
        # Format: Tuple: ("Sample Expense Category", "User Expense 00")
        isStringsValid, stringErrorMessages = functions_budget.validate_strings(self.expenseCategoryList, checkSpecialKeys=True, checkforWhiteSpace=True)

        # Checks is the string is valid
        if isStringsValid == True:

            # Creates the expenseCategoryList in the data dictionary
            # Example: "expenseCategoryList": ["Grocery", "Car"]
            data["expenseCategoryList"] = self.expenseCategoryListName
            
            # Creates a new dictionary entry for each expense category
            # Example: "Grocery": {} "Car": {}
            for x in self.expenseCategoryListName:
                data[x] = {}

            # ----------
            # Removes current page / Setup next page
            self.destroy()
            
            # Skip Options - If user selects skip pages then go directly to the budget page
            if skipPage == True:
                self.nextPage = CalculateBudget(self.master)
            
            # User selects to enter the options manually before going to the budget page
            else:
                self.nextPage = GetInputExpenses(self.master)
            
            self.nextPage.pack()

        # ----------
        # Error Message Window Popup detailing the User Input Errors
        else:

            functions_budget.error_message_window(self, stringErrorMessages)

        # ----------


class GetInputExpenses(ttk.Frame):
    
    # By default sets expenseNumber and expenseGroupNumber to 0
    def __init__(self, parent, expenseNumber=0, expenseGroupNumber=0):
        super().__init__(parent)
        self.expenseGroupNumber = expenseGroupNumber
        self.expenseNumber = expenseNumber

        # ----------
        # Creates temporary list to temporarily store the input label data
        self.userInputExpenseGroupList = []

        # ----------
        
        # Initial Text
        tk.Label(self, text=f"\nHello {data['name']} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=creditNames).pack(pady=5)
        tk.Label(self, text=f"\nTotal Income: ${data['income']:.2f}").pack(pady=5)

        # ----------
        # Instructions to the user on how to properly input a valid input
        
        tk.Label(self, text=f"\n{data['expenseCategoryList'][self.expenseGroupNumber]} Expense {self.expenseNumber+1:02d}").pack(pady=5)
        tk.Label(self, text="\nEnter an expense in format: \"Type Cost\"").pack(pady=5)
        
        # Add entries to the temporary dictionary
        self.y = tk.Entry(self)
        self.y.pack(pady=5)
        self.userInputExpenseGroupList.append(self.y)

        # ----------
        # Button with message informing the user what is about to become submitted if the button is pressed
        
        tk.Button(self, text=f"Submit {data['expenseCategoryList'][self.expenseGroupNumber]} Expense {self.expenseNumber+1:02d}", command=self.inputExpenses).pack(pady=15)
        
        # ----------
        # JF - Updated: Next Button will appear even if there are zero entries, since it is valid for zero entries to be input into the category
        
        # if self.expenseNumber > 0:
            
        # ----------
        # Next Button message will change depending on the next expense category

        if self.expenseGroupNumber+1 < len(data["expenseCategoryList"]):
            nextText = f"Go to next category: {data['expenseCategoryList'][self.expenseGroupNumber+1]} (Ignore Current Input)"
            tk.Button(self, text=nextText, command=self.goNextCategory).pack(pady=15)
            skipText = "Go to calculate budget (Ignore Current Input)"
            tk.Button(self, text=skipText, command=self.goNextPage).pack(pady=15)

        # ----------
        # Next Button message will show generic next text label if it has reached the end of the expenseCategoryList
        
        else:
            nextText = "Go to calculate budget (Ignore Current Input)"
            tk.Button(self, text=nextText, command=self.goNextPage).pack(pady=15)
    
    # ----------

    def inputExpenses(self):
        """
        The purpose of this method is the get the user inputExpenses,
        validate the result,
        append it to the data dictionary,
        and repeat the same class GetInputExpenses again

        """

        # Gets the expense name category from the expense category list
        expenseName = data['expenseCategoryList'][self.expenseGroupNumber]

        # Checks for valid input
        text = self.y.get().strip().lower()
        isValidInput, errorMessage, inputType, inputExpense = functions_budget.validate_split_string(text, expenseName, data)

        # ----------
        # If input is valid check
        if isValidInput == True:
            
            # Add the dictionary key/value the Type Cost to its category in the data nested dictionary
            data[expenseName][inputType] = inputExpense
            
            # ----------
            # Repeats same page again with expenseNumber increased by 1
            
            self.destroy()
            self.nextPage = GetInputExpenses(self.master, self.expenseNumber+1, self.expenseGroupNumber)
            self.nextPage.pack()

        # ----------
        # Error Message Window Popup detailing the User Input Errors
        else:

            functions_budget.error_message_window(self, errorMessage)

    # ----------   
        
    def goNextCategory(self):
        """
        The purpose of this method is to move on the
            next category when the button can be utilized
            for going to the next pattern is pressed.

        """

        # Removes current page
        self.destroy()

        # Repeats the same class, except increased expense group number and reset expense number to 0
        self.nextPage = GetInputExpenses(self.master, 0, self.expenseGroupNumber+1)
        self.nextPage.pack()

    # ----------

    def goNextPage(self):
        """
        The purpose of this method is to move on the
            next page when the button can be utilized
            for going to the next page after all the categories have entries

        """

        # Removes current page
        self.destroy()

        # Setup next page
        self.nextPage = CalculateBudget(self.master)
        self.nextPage.pack()

    # ----------

# ----------------------------------------

class CalculateBudget(ttk.Frame):

    # DB
    def __init__(self, parent, fileName="output_file.json"):
        # JF
        super().__init__(parent)
        # DB
        self.fileName = fileName

        # JF
        # Initial Text
        tk.Label(self, text=f"\nHello {data['name']} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=creditNames).pack(pady=5)
        tk.Label(self, text=f"Total Income: ${data['income']:.2f}").pack(pady=5)

        # DB
        self.totalsLabel = tk.Label(self)
        self.totalsLabel.pack(pady=5)
        self.refreshTotals()

        # Expense editor
        editor = ttk.LabelFrame(self, text="Edit Expenses", padding=15)
        editor.pack(pady=10, fill="x")
        ttk.Label(editor, text="Category").pack(anchor="w")
        self.category = ttk.Combobox(editor, values=data["expenseCategoryList"], state="readonly")
        self.category.pack(fill="x")
        self.category.current(0)
        self.category.bind("<<ComboboxSelected>>", self.refreshExpenses)

        self.expenseList = tk.Listbox(editor, height=5, exportselection=False)
        self.expenseList.pack(fill="x", pady=5)
        self.refreshExpenses()

        ttk.Label(editor, text="Enter expense and amount (example: snack 5.00)").pack(anchor="w")
        self.expenseEntry = ttk.Entry(editor)
        self.expenseEntry.pack(fill="x")
        
        row1 = ttk.Frame(editor)
        row1.pack(fill="x")

        ttk.Button(row1, text="Add Expense", command=self.addExpense).pack(side="left", pady=5)
        ttk.Button(row1, text="Delete Selected", command=self.deleteExpense).pack(side="right", pady=5)

        # JF - Add and Delete Expense Category
        row2 = ttk.Frame(editor)
        row2.pack(fill="x")

        ttk.Button(row2, text="Add Category", command=self.addExpenseCategory).pack(side="left", pady=5)
        ttk.Button(row2, text="Delete Selected Category", command=self.deleteExpenseCategory).pack(side="right", pady=5)

        ttk.Button(self, text="Save Budget (JSON)", command=self.write_to_file_json).pack(pady=8)
        ttk.Button(self, text="Save as TXT", command=self.write_to_file_txt).pack(pady=8)

        # JF
        # Load Button - when user wants to load from an existing json file
        tk.Button(self, text="Import a new Json File (Overwrites existing data dictionary)", command=self.goLoadFile).pack(pady=20)

        # Start New Button - when user wants to clear and go through the process of adding completely new data
        tk.Button(self, text="Start New (Overwrites existing data dictionary)", command=self.goStartOver).pack(pady=20)

    # ----------
    
    # DB
    def refreshTotals(self):
        expenses, balance, message = self.calculateBudget()
        self.totalsLabel.config(text=f"Total Expenses: ${expenses:.2f}\nTotal Balance: ${balance:.2f}\n{message}")

    def refreshExpenses(self, event=None):
        self.expenseList.delete(0, tk.END)
        for name, amount in data[self.category.get()].items():
            self.expenseList.insert(tk.END, f"{name}  ${amount:.2f}")

    def addExpense(self):
        category = self.category.get()
        text = self.expenseEntry.get().strip().lower()
        valid, error, name, amount = functions_budget.validate_split_string(text, category, data)
        if not valid:
            #messagebox.showerror("Invalid expense", error, parent=self)
            # JF - use existing error window function
            functions_budget.error_message_window(self, error)
            return

        data[category][name] = amount
        self.expenseEntry.delete(0, tk.END)
        self.refreshExpenses()
        self.refreshTotals()

    def deleteExpense(self):
        selection = self.expenseList.curselection()
        if not selection:
            messagebox.showinfo("Select an expense", "Click the expense you want to delete.", parent=self)
            return

        expenses = data[self.category.get()]
        name = list(expenses)[selection[0]]
        del expenses[name]
        self.refreshExpenses()
        self.refreshTotals()

    # ----------
    
    # JF
    def calculateBudget(self):

        # Adds total expenses
        totalExpenses = sum([data[x][y] for x in data["expenseCategoryList"] for y in data[x]])

        # uses calc balance function to find the total balance
        balanceCalculated = functions_budget.calc_balance(data["income"], totalExpenses)

        # uses financial status to output a message depending on the financial status
        balanceMessage = functions_budget.financial_status(balanceCalculated)

        # Returns a calculated budget
        return totalExpenses, balanceCalculated, balanceMessage

    # ----------
    
    # JF
    def addExpenseCategory(self):
        """
        The purpose of this function is to validate the string, and if validated, then add the expense category

        """

        # -----
        def checkAddExpenseCategory(self, userInputExpenseCategory):

            # Checks for string validation
            isStringsValid, errorMessage = functions_budget.validate_strings([(userInputExpenseCategory, "Expense Category")], checkSpecialKeys=True, checkforWhiteSpace=True)
            
            # Validated String
            if isStringsValid:

                data["expenseCategoryNumber"] += 1

                data["expenseCategoryList"].append(userInputExpenseCategory)

                data[userInputExpenseCategory] = {}

                # Reloads the data
                self.category["values"] = data["expenseCategoryList"]
                self.category.current(0)
                self.refreshExpenses()
                self.refreshTotals()
                
                # Success Message, also closes window
                add_category_window.destroy()
                messagebox.showinfo("Notice", f"Expense Category: {userInputExpenseCategory} Added", parent=self)
                
            # Invalid String
            else:

                # Error Message Window
                functions_budget.error_message_window(self, errorMessage)

        # ----------

        # Creates a new window to add the expense category
        add_category_window = Toplevel(self)
        add_category_window.title("Add Category")
        add_category_window.geometry("1000x300")

        # Gets expense category number count
        x = data["expenseCategoryNumber"] + 1

        # Info and Entry box to add the string
        tk.Label(add_category_window, text=f"\nEnter the name for Expense Category {x:02d}:").pack(pady=5)
        userInputExpenseCategory = tk.Entry(add_category_window)
        userInputExpenseCategory.pack(pady=5)

        # Button to submit add expense category
        ttk.Button(add_category_window, text=f"Add Expense Category {x:02d}", command= lambda: checkAddExpenseCategory(self, userInputExpenseCategory.get().strip().capitalize())).pack(pady=5)

        # ----------
        # Close Window Button

        tk.Button(add_category_window, text="Close", command=lambda: add_category_window.destroy()).pack(pady=10)
        
        # Enter/Return Keybind also works to close the window
        add_category_window.bind("<Return>", lambda event: add_category_window.destroy())

    # ----------
    
    def deleteExpenseCategory(self):
        """
        The purpose of this function is to delete an entire category of data, if the user confirms yes
        
        """

        # Gets the current category selected and confirms for deletion
        name = self.category.get()
        deleteConfirmation = messagebox.askyesno(title="Notice", message=f"Delete Category: {name} ?")
        
        # Confirms for deletion and the category is not the last category remaining
        if deleteConfirmation and len(data["expenseCategoryList"]) > 1:
            
            # Deletes the Data
            data["expenseCategoryList"].remove(name)
            del data[name]

            # Reloads the data
            self.category["values"] = data["expenseCategoryList"]
            self.category.current(0)
            self.refreshExpenses()
            self.refreshTotals()

            # Success Message
            messagebox.showinfo("Notice", f"Category: {name} Deleted", parent=self)

        # Category cannot be deleted if there this is the last category remaining
        elif deleteConfirmation and len(data["expenseCategoryList"]) <= 1:
            errorMessage = ["There must be at least 1 expense category", "Category Not Deleted"]
            functions_budget.error_message_window(self, errorMessage)
        
        # User selected no on the deleteConfirmation
        else:
            errorMessage = ["User did not confirm deletion", "Category Not Deleted"]
            functions_budget.error_message_window(self, errorMessage)

    # ----------

    def write_to_file_json(self):
        """
        The purpose of this method is to print out
            the expenses data onto a file in json format
        
        """

        # DB
        path = Path(self.fileName)
        temporaryPath = None
        try:
            # Write the full budget before replacing the previous file.
            with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as outputFile:
                temporaryPath = Path(outputFile.name)
                json.dump(data, outputFile, indent=4, allow_nan=False)
            temporaryPath.replace(path)
        except (OSError, ValueError) as error:
            # messagebox.showerror("Could not save budget", str(error), parent=self)
            # JF - use existing error window function
            functions_budget.error_message_window(self, [f"Could not save budget: {error}"])

            return
        finally:
            if temporaryPath is not None:
                temporaryPath.unlink(missing_ok=True)

        messagebox.showinfo("Budget saved", str(path.resolve()), parent=self)

    # JF
    # ----------

    def write_to_file_txt(self):
        """
        The purpose of this method is to print out
            the expenses data onto a file in plaintext format
        
        """

        # Creates and overwrites a new file: output_file.txt
        with open("output_file.txt", "w") as outputFile:

            # Uses the data dictionary expenseCategoryList as reference for dictionary value entries
            for x in data["expenseCategoryList"]:
                
                # Category Title
                outputFile.write(f"{x}\n")
                
                # Gets each values in the nested dictionary for each expense category
                for y in data[x]:

                    # Prints the data in format: "type : $cost"
                    outputFile.write(f"{y} : ${data[x][y]:.2f}\n")
                
                # Outputs a newline to seperate each category
                outputFile.write("\n")
        
        messagebox.showinfo("Budget saved", "Budget saved", parent=self)

    # --------------------

    # Get and verify JSON File input
    def goLoadFile(self):

        # Replaces data dictionay with the new file, sets it as a global variable
        global data
        # DB
        isValidFile, loadedData, fileName = functions_budget.validate_json_file(self)

        # JF
        # Only moves on to the calculate budget page if the file is valid
        if isValidFile == True:
            # DB
            data = loadedData
            # JF
            # Removes current page
            self.destroy()

            # Setup next page
            # DB
            self.nextPage = CalculateBudget(self.master, fileName)
            # JF
            self.nextPage.pack()

    # --------------------

    # Starts the user input data screen again, clears existing data
    def goStartOver(self):

        # Reset empty global dictionary data
        global data
        data = {}

        # Removes current page
        self.destroy()

        # Setup next page
        self.nextPage = InitialPage(self.master)
        self.nextPage.pack()

# ----------------------------------------

# mainloop() keeps the window open
BudgetBuddyGUI().mainloop()

# ----------------------------------------
