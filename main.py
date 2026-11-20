# ----------------------------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy
# main.py

# ----------------------------------------

# Imports Tkinter
import tkinter as tk
from tkinter import messagebox, Toplevel, ttk

# Imports classes_10.py and functions_10.py
from library import functions_budget
from library.classes_budget import Budget

# Imports math
import math

# ----------------------------------------

# Stores the global data as a dictionary
global data
data = {}


# Example valid JSON string that this project accepts
"""

EXAMPLE JSON:

{
    "name": "user name here",
    "income": 12345.67,
    "expenseCategoryNumber": 2,
    "expenseCategoryList": ["Grocery", "Car"],
    "Grocery": [
        ["milk": 10.00],
        ["apples": 15.45]
    ],
    "Car": {
        ["gas", 15.45],
        ["tires", 49.37]
    }
}


EXAMPLE TEXT:

Grocery
milk : $10.00
apples : $15.45

Car
gas : $15.45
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
        self.geometry("1500x1000")

        # Initial Frame
        self.initialPage = ttk.Frame(self)

        # Title
        tk.Label(self.initialPage, text="Budget Buddy GUI Project").pack(pady=20)

        # Title Authors
        tk.Label(self.initialPage, text="Justin Fu, Dylan Butler, Claire Liao").pack(pady=20)
        
        # Start Button - when user does not want to load from an existing json file
        tk.Button(self.initialPage, text="Start", command=self.goNextPage).pack(pady=20)
        
        
        # Load Button - when user wants to load from an existing json file
        #tk.Button(self.initialPage, text="Load from JSON File", command=self.goNextPage).pack(pady=20)
        
        # Testing Purposes - Skip to a specific page when testing running file
        tk.Button(self.initialPage, text="Skip", command=self.testSkipPage).pack(pady=20)
        
        # Load Initial Page
        self.initialPage.pack()
    
    # --------------------
    
    # Go to the next page
    def goNextPage(self):

        # Removes current page
        self.initialPage.pack_forget()
        self.initialPage.destroy()

        # Setup next page
        self.nextPage = InitialPage(self)
        self.nextPage.pack()

    # --------------------
    
    # Testing Purposes
    def testSkipPage(self):

        testdata = {
            "name": "user name here",
            "income": 12345.67,
            "expenseCategoryNumber": 2,
            "expenseCategoryList": ["Grocery", "Car"],
            "Grocery": [],
            "Car": []
        }
        global data
        data = testdata

        
        # Removes current page
        self.initialPage.pack_forget()
        self.initialPage.destroy()

        # Setup next page
        self.nextPage = GetInputExpenses(self)
        self.nextPage.pack()


    # --------------------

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
        tk.Label(self, text="\nNumber of Expense Categories:\nExample: Grocery, Car == 2").pack(pady=5)
        self.expenseCategoryNumber = tk.Entry(self)
        self.expenseCategoryNumber.pack(pady=5)


        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Continue", command=self.goNextPage).pack(pady=40)

    # --------------------

    def goNextPage(self):
        """
        The purpose of this function is to validate the input.
        If the input is invalid, will launch a popup explaining the error details to the user.
        If the input is valid, then will go to the next page, class InitialBudget

        """

        # Format: Tuple: (number, input type, input name)
        userNumberInputList = [(self.incomeEntry.get(), "Float", "Income Entry"), (self.expenseCategoryNumber.get(), "Integer", "Expense Category Number")]
        isNumbersValid, errorMessages = functions_budget.validate_numbers(userNumberInputList)

        # Format: Tuple: (name, "User Name")
        userStringInputList = [(self.nameEntry.get(), "User Name")]
        isStringsValid, stringErrorMessages = functions_budget.validate_strings(userStringInputList)

        # ----------
        # if/else statement for the 
        if isNumbersValid == True and isStringsValid == True:

            # ---------- 
            # Validated Input gets added to the dictionary entries
            data["name"] = self.nameEntry.get().strip().capitalize()
            data["income"] = float(self.incomeEntry.get())
            data["expenseCategoryNumber"] = int(self.expenseCategoryNumber.get())

            # ---------- 
            # Removes current page / Setup next page
            self.pack_forget()
            self.destroy()
            self.nextPage = InitialBudget(self.master)
            self.nextPage.pack()

            # ---------- 
        
        # ----------
        # Error Message Window Popup detailing the User Input Errors
        else:

            # ----------    
            # Creats the Error Window

            error_window = Toplevel(self)
            error_window.title("Error Message")
            error_window.geometry("1000x500")

            # ----------
            # Error Window Text
            
            tk.Label(error_window, text="\nERROR").pack(pady=5)
            tk.Label(error_window, text="Error Messages:").pack(pady=5)
            
            # ----------
            # Outputs all Feedback Messages

            totalErrorMessages = stringErrorMessages + errorMessages
            for x in totalErrorMessages:
                tk.Label(error_window, text = x).pack(pady=5)

            # ----------
            # Close Window Button

            tk.Label(error_window, text=f"\n").pack(pady=5)
            tk.Button(error_window, text="Close", command=lambda: error_window.destroy()).pack(pady=10)
            
            # Enter/Return Keybind also works to close the window
            error_window.bind("<Return>", lambda event: error_window.destroy())

        # ----------

# ----------------------------------------

class InitialBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        # ----------
        # Initial Text

        tk.Label(self, text=f"\nHello {data['name']} this is the budgeting assistant!").pack(pady=5)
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
        tk.Button(self, text="Continue", command=self.goNextPage).pack(pady=10)

    # ----------
    
    def goNextPage(self):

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
        # List Comprehension: Retrieves the expenseCategoryListName and puts it into a list for functions_budget.validate_strings function
        self.expenseCategoryList = [

            # Each item is a tuple
            (y, f"User Expense {x+1:02d}")

            # for loop builds the list self.expenseCategoryList
            for x, y in enumerate(self.expenseCategoryListName)
        ]
        
        # ----------
        # String Validation - Strings cannot be empty
        isStringsValid, stringErrorMessages = functions_budget.validate_strings(self.expenseCategoryList)

        # Checks is the string is valid
        if isStringsValid == True:

            # Creates the expenseCategoryList in the data dictionary
            # Example: "expenseCategoryList": ["Grocery", "Car"]
            data["expenseCategoryList"] = self.expenseCategoryListName
            
            # Creates a new dictionary entry for each expense category
            # Example: "Grocery": [], "Car": []
            for x in self.expenseCategoryListName:
                data[x] = []
            
            # Testing Purposes - Dictionary data
            # print(data)

            # ----------
            # Removes current page / Setup next page

            self.pack_forget()
            self.destroy()
            self.nextPage = GetInputExpenses(self.master)
            self.nextPage.pack()

        # ----------
        # Error Message Window Popup detailing the User Input Errors
        else:

            # ----------    
            # Creats the Error Window

            error_window = Toplevel(self)
            error_window.title("Error Message")
            error_window.geometry("1000x500")

            # ----------
            # Error Window Text
            
            tk.Label(error_window, text="\nERROR").pack(pady=5)
            tk.Label(error_window, text="Error Messages:").pack(pady=5)
            
            # ----------
            # Outputs all Feedback Messages

            for x in stringErrorMessages:
                tk.Label(error_window, text = x).pack(pady=5)

            # ----------
            # Close Window Button

            tk.Label(error_window, text=f"\n").pack(pady=5)
            tk.Button(error_window, text="Close", command=lambda: error_window.destroy()).pack(pady=10)
            
            # Enter/Return Keybind also works to close the window
            error_window.bind("<Return>", lambda event: error_window.destroy())

        # ----------


class GetInputExpenses(ttk.Frame):
    
    def __init__(self, parent, expenseNumber=0, expenseGroupNumber=0):
        super().__init__(parent)
        self.expenseGroupNumber = expenseGroupNumber
        self.expenseNumber = expenseNumber

        # ----------

        self.userInputExpenseGroupList = []

        # ----------
        
        tk.Label(self, text=f"\nHello {data['name']} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=f"\nTotal Income: ${data["income"]:.2f}").pack(pady=5)

        # ----------
        
        tk.Label(self, text=f"\n{data['expenseCategoryList'][self.expenseGroupNumber]} Expense {self.expenseNumber+1:02d}").pack(pady=5)
        tk.Label(self, text="\nEnter an expense in format: \"Type Cost\"").pack(pady=5)
        
        self.y = tk.Entry(self)
        self.y.pack(pady=5)
        self.userInputExpenseGroupList.append(self.y)

        # ----------
        
        tk.Button(self, text=f"Submit {data['expenseCategoryList'][self.expenseGroupNumber]} Expense {self.expenseNumber+1:02d}", command=self.inputExpenses).pack(pady=15)
        
        # ----------
        
        if self.expenseNumber > 0:
            if self.expenseGroupNumber+1 < len(data["expenseCategoryList"]):
                nextText = f"Go to next category: {data['expenseCategoryList'][self.expenseGroupNumber+1]}"
                tk.Button(self, text=nextText, command=self.goNextCategory).pack(pady=15)

            else:
                nextText = "Next"
                tk.Button(self, text=nextText, command=self.goNextPage).pack(pady=15)
    
    # ----------

    def inputExpenses(self):

        
        text = self.y.get().strip().lower()
        isValidInput, errorMessage, inputType, inputExpense = functions_budget.validate_split_string(text)

        
        if isValidInput == True:
            self.pack_forget()
            self.destroy()
            expenseName = data['expenseCategoryList'][self.expenseGroupNumber]

            
            data[expenseName].append([inputType, inputExpense])
            
            # Testing Purposes - Dictionary data
            print(data)
            
            
            
            self.nextPage = GetInputExpenses(self.master, self.expenseNumber+1, self.expenseGroupNumber)
            self.nextPage.pack()

        # ----------
        # Error Message Window Popup detailing the User Input Errors
        else:

            # ----------    
            # Creats the Error Window

            error_window = Toplevel(self)
            error_window.title("Error Message")
            error_window.geometry("1000x500")

            # ----------
            # Error Window Text
            
            tk.Label(error_window, text="\nERROR").pack(pady=5)
            tk.Label(error_window, text="Error Messages:").pack(pady=5)
            
            # ----------
            # Outputs all Feedback Messages

            tk.Label(error_window, text = f"{errorMessage}").pack(pady=5)

            # ----------
            # Close Window Button

            tk.Label(error_window, text=f"\n").pack(pady=5)
            tk.Button(error_window, text="Close", command=lambda: error_window.destroy()).pack(pady=10)
            
            # Enter/Return Keybind also works to close the window
            error_window.bind("<Return>", lambda event: error_window.destroy())

    # ----------   
        
    def goNextCategory(self):

        self.pack_forget()
        self.destroy()

        self.nextPage = GetInputExpenses(self.master, 0, self.expenseGroupNumber+1)
        self.nextPage.pack()

    # ----------

    def goNextPage(self):

        self.pack_forget()
        self.destroy()

        self.nextPage = CalculateBudget(self.master)
        self.nextPage.pack()

    # ----------

# ----------------------------------------

class CalculateBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text="Hello World!").pack(pady=5)
        print(data)



    def write_to_file(self):
        """
        The purpose of this method is to print out the expenses data onto a file
        
        """

        pass

# ----------------------------------------

# mainloop() keeps the window open
BudgetBuddyGUI().mainloop()

# ----------------------------------------
