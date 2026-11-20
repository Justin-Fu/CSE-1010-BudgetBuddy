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
    name: "user name here",
    income: 12345.67,
    expenseCategoryNumber: 2,
    expenseCategoryList: [Grocery, Car],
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
        
        
        self.initialPage.pack()
    
    # --------------------
    
    def goNextPage(self):
        """
        The purpose of the function is to go to the next tk.Frame

        """

        # Removes current page
        self.initialPage.pack_forget()

        # Setup next page
        self.nextPage = InitialPage(self)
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


        #ttk.Button(self, text="Open window", command=lambda: self.show_page(initialBudget)).pack(padx=20, pady=20)
        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Continue", command=self.goNextPage).pack(pady=40)
        #self.bind("<Return>", lambda event: self.goNextPage())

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

        userStringInputList = [(self.nameEntry.get(), "User Name")]
        isStringsValid, stringErrorMessages = functions_budget.validate_strings(userStringInputList)

        # ----------
        # if/else statement for the 
        if isNumbersValid == True and isStringsValid == True:

            # ---------- 
            # Validated Input gets added to the dictionary entries
            data["name"] = self.nameEntry.get().capitalize().strip()
            data["income"] = float(self.incomeEntry.get())
            data["expenseCategoryNumber"] = int(self.expenseCategoryNumber.get())

            # ---------- 
            # Removes current page / Setup next page
            self.pack_forget()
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
            
            # Enter/Return Keybing also works to close the window
            error_window.bind("<Return>", lambda event: error_window.destroy())

        # ----------

# ----------------------------------------

class InitialBudget(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        tk.Label(self, text=f"\nHello {data["name"]} this is the budgeting assistant!").pack(pady=5)
        tk.Label(self, text=f"\nIncome: ${data["income"]:.2f}").pack(pady=5)

        self.userInputExpenseCategoryListName = []

        for x in range(data["expenseCategoryNumber"]):
            tk.Label(self, text=f"\nEnter the name for Expense Category {x+1:02d}:").pack(pady=5)
            y = tk.Entry(self)
            y.pack(pady=5)

            self.userInputExpenseCategoryListName.append(y)

        tk.Label(self, text=f"\n").pack(pady=5)
        tk.Button(self, text="Continue", command=self.goNextPage).pack(pady=10)

    def goNextPage(self):

        # List Comprehension: Retrives the Expense Category List from the tk.Entry when the tk.Button is pressed
        self.expenseCategoryListName = [
            x.get().capitalize()
            for x in self.userInputExpenseCategoryListName
        ]

        self.expenseCategoryList = [
            (y, f"User Expense {x+1:02d}")
            for x, y in enumerate(self.expenseCategoryListName)
        ]
        
        isStringsValid, stringErrorMessages = functions_budget.validate_strings(self.expenseCategoryList)


        if isStringsValid == True:

            #print(self.expenseCategoryListName)

            data["expenseCategoryList"] = self.expenseCategoryListName
            

            print(data)

            self.pack_forget()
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
            
            # Enter/Return Keybing also works to close the window
            error_window.bind("<Return>", lambda event: error_window.destroy())

        # ----------


class GetInputExpenses(ttk.Frame):
    # ----------
    
    def __init__(self, parent):
        super().__init__(parent)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)



        pass
    
    def inputExpenses(self):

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

# mainloop() keeps the window open
BudgetBuddyGUI().mainloop()

# ----------------------------------------
