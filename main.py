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

# Imports json
import json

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
        self.geometry("1500x1000")

        # Initial Frame
        self.initialPage = ttk.Frame(self)

        # Title
        tk.Label(self.initialPage, text="Budget Buddy GUI Project").pack(pady=20)

        # Title Authors
        tk.Label(self.initialPage, text="By: Justin Fu").pack(pady=20)
        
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

        # Set empty global dictionary data
        global data
        data = {}

        # Setup next page
        self.nextPage = InitialPage(self)
        self.nextPage.pack()

    # --------------------
    
    # Testing Purposes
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
        self.initialPage.pack_forget()
        self.initialPage.destroy()

        # Setup next page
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
        The purpose of this method is to validate the input.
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
            # Example: "Grocery": {} "Car": {}
            for x in self.expenseCategoryListName:
                data[x] = {}
            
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
        # Next Button will only appear after the 1st entry is input and validated
        
        if self.expenseNumber > 0:
            
            # ----------
            # Next Button message will change depending on the next expense category

            if self.expenseGroupNumber+1 < len(data["expenseCategoryList"]):
                nextText = f"Go to next category: {data['expenseCategoryList'][self.expenseGroupNumber+1]} (Ignore Current Input)"
                tk.Button(self, text=nextText, command=self.goNextCategory).pack(pady=15)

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
            self.pack_forget()
            self.destroy()

            # Add the dictionary key/value the Type Cost to its category in the data nested dictionary
            data[expenseName][inputType] = inputExpense
            
            # Testing Purposes - Dictionary data
            # print(data)
            
            # ----------
            # Repeats same page again with expenseNumber increased by 1
            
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
        """
        The purpose of this method is to move on the
            next category when the button can be utilized
            for going to the next pattern is pressed.

        """

        # Removes current page
        self.pack_forget()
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
        self.pack_forget()
        self.destroy()

        # Setup next page
        self.nextPage = CalculateBudget(self.master)
        self.nextPage.pack()

    # ----------

# ----------------------------------------

class CalculateBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        # Initial Text
        tk.Label(self, text=f"\nHello {data['name']} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=f"\nTotal Income: ${data['income']:.2f}").pack(pady=5)

        totalExpenses, balanceCalculated, balanceMessage = self.calculateBudget()

        tk.Label(self, text=f"Total Expenses: ${totalExpenses:.2f}").pack(pady=5)
        tk.Label(self, text=f"Total Balance: ${balanceCalculated:.2f}").pack(pady=5)
        tk.Label(self, text=f"{balanceMessage}").pack(pady=5)
        
        # Testing Purposes: prints totalExpenses, balanceCalculated, and balanceMessage
        #print(totalExpenses)
        #print(balanceCalculated)
        #print(balanceMessage)

        # Buttons to save as json file or txt file
        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Save as json file", command=self.write_to_file_json).pack(pady=10)
        tk.Button(self, text="Save as txt file", command=self.write_to_file_txt).pack(pady=10)
        
        # Testing Purposes: prints the dictionary data
        # print(data)

    # ----------
    
    def calculateBudget(self):

        totalExpenses = sum([data[x][y] for x in data["expenseCategoryList"] for y in data[x]])

        balanceCalculated = functions_budget.calc_balance(data["income"], totalExpenses)

        balanceMessage = functions_budget.financial_status(balanceCalculated)

        return totalExpenses, balanceCalculated, balanceMessage

    # ----------

    def write_to_file_json(self):
        """
        The purpose of this method is to print out
            the expenses data onto a file in json format
        
        """

        # Creates and overwrites a new file: output_file.json
        with open("output_file.json", "w") as outputFile:
            
            # Creats the json data
            json.dump(data, outputFile, indent=4)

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

# ----------------------------------------

# mainloop() keeps the window open
BudgetBuddyGUI().mainloop()

# ----------------------------------------
