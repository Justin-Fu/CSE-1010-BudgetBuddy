# JF
# --------------------

# Justin Fu
# Dylan Butler
# Claire Liao

# CSE-1010-807

# CSE-1010 BudgetBuddy
# functions_budget.py

# --------------------

# Imports Tkinter
import tkinter as tk
from tkinter import messagebox, Toplevel, ttk, filedialog

# Imports math and os
import math, os

# Import json
import json, jsonschema
from jsonschema import validate

# --------------------

def get_validate_numbers(userInputValue, inputType):
    """
    The purpose of this function is to get each number value,
        whether it is a integer or float value,
        and to make sure that the user input is a valid input.

    """

    # Checks if the user input value is a valid integer or float, depending on the inputType
    try:
        
        # Input Type is a integer
        if inputType == "Integer":
            integerValue = int(userInputValue)
        
        # Input Type is a float
        elif inputType == "Float":
            integerValue = float(userInputValue)
        
        # Error Message if inputType variable is not correct
        else:
            return False, f"Invalid {inputType}"

        
        # Checks for infinity or nan values (applicable for float values)
        if not math.isinf(integerValue) and not math.isnan(integerValue):
            
            # Checks for a positive number input
            if integerValue > 0:
                return True, "Valid Input"
            
    # -----
    # Error Handling

            # Error Message for negative numbers
            else:
                return False, f"{inputType} must be positive"
        
        # Error Message for infinity and nan values
        else:
            return False, f"{inputType} cannot be a inf or NaN value"
    
    # Error Message for invalid integer / float
    except:
        return False, f"Invalid {inputType}"

# --------------------

def validate_numbers(validateList):
    """
    The purpose of the function is to go through each value in the parameter validateList,
        and to make sure the user input is valid,
        while giving feedback to the user on how to correct the input,
        if the input is an invalid input.

    """

    # Stores error messages
    errorMessages = []
    
    # isNumbersValid is set to default true and will be set to false if there is an invalid input
    isNumbersValid = True
    for x in validateList:

        # users get validate numbers function to determine if a number is valid
        validStatus, message = get_validate_numbers(x[0], x[1])

        # Appends the error message to the error messages list
        errorMessages.append(f"{x[2]} - {message}")

        # Sets isNumbersValid to False if there is any invalid input
        if validStatus == False:
            isNumbersValid = False

    return isNumbersValid, errorMessages

# --------------------

def validate_strings(validateList, checkSpecialKeys, checkforWhiteSpace):
    """
    The purpose of this function is the validate the user input strings
        if checkSpecialKeys is set to True, then will prevent the string from having the same string as special categories to prevent user confusion
        checks for duplicate strings that already exist and prevent empty strings from being validated

    """

    # Stores error messages for each string
    stringErrorMessages = []

    # Stores any existing strings
    existingStrings = []

    # Special Categories
    specialCategories = ["name", "income", "expensecategorynumber", "expensecategorylist"]
    
    # isStringsValid is set to default True, unless there is an invalid string, then it will be set to False
    isStringsValid = True
    for x in validateList:
    
        try:
            # x[0] is the user input
            userInput = x[0]

        # Checks for IndexError
        except IndexError:
            stringErrorMessages.append(f"String Cannot be Empty")
            isStringsValid = False
            return isStringsValid, stringErrorMessages

        # x[1] is the category of the item
        # Example: "John Smith", "User Name"
        # Example: "Grocery", "User Expense 01"

        # Checks for empty strings
        if len(userInput) == 0:
            stringErrorMessages.append(f"{x[1]} - String Cannot be Empty")
            isStringsValid = False
        
        # Checks for duplicate strings
        elif userInput in existingStrings:
            stringErrorMessages.append(f"{x[1]} - Duplicate String")
            isStringsValid = False

        # if checkforWhiteSpace is True, then checks that string is only len of 1
        elif len(userInput.split(" ")) > 1 and checkforWhiteSpace == True:
            stringErrorMessages.append(f"{x[1]} - String Cannot contain Whitespaces")
            isStringsValid = False
        
        # If checkSpecialKeys is True, then checks for if string is in special category
        elif userInput.lower() in specialCategories and checkSpecialKeys == True:
            stringErrorMessages.append(f"{x[1]} - Cannot be the same name as a special category")
            isStringsValid = False

        # if valid input then appends to existing strings list
        else:
            stringErrorMessages.append(f"{x[1]} - Valid Input")
            existingStrings.append(userInput)
            
    # Returns result if the stinrgs are valid and their error messages
    return isStringsValid, stringErrorMessages

# --------------------

def validate_split_string(userInput, expenseName, data):
    """
    The purpose of this function is to handle the user input
    and validate it into a string userInputType
    and an float userInputExpense.

    """

    userInput = userInput.split()
    
    # Checks if the length of the user input string is exactly 2
    if len(userInput) == 2:
        try:
            
            # Gets the user input type string variable and a float value for the user input expense variable
            # float value is rounded to the 2nd decimal
            userInputType = str(userInput[0]).strip().lower()
            userInputExpense = round(float(userInput[1]), 2)

            # Checks for duplicate entries
            if userInputType in data[expenseName]:

                duplicateOverwrite = messagebox.askyesno(title="Notice", message="Entry already exists:\nOverwrite existing entry?") 

                if duplicateOverwrite == False:
                    # Error Message for Duplicate Entries
                    return False, ["Duplicate Entry"], None, None


            # Checks for infinity or nan values
            if not math.isinf(userInputExpense) and not math.isnan(userInputExpense):
                
                # Checks for negative or zero values
                if userInputExpense > 0:

                    # Returns validated input
                    # The input type and expense is in a tuple, type is a string, expense is an float
                    return True, ["Valid Input"], userInputType, userInputExpense

        # -----
        # Error Handling

                # Error Message for negative values or zero value
                else:
                    return False, ["input a valid positive float input for Cost"], None, None

            # Error Message for inf or NaN values
            else:
                return False, ["no infinity or NaN values"], None, None   

        # Error Message in case of ValueError where the second entry of the list is not a valid float
        except:
            return False, ["Type must be a string and Cost must be a float"], None, None
            

    # Error Message in case of the list length does not match exactly 2
    else:
        return False, ["Type must be a one string and Cost must be one float, seperated by a space"], None, None

# --------------------

def validate_json_file(self):
    """
    The purpose of this file is to get the json file from the user, and validate that the file exists, and the json syntax is valid
        Using jsonschema, the json file is also checked to match the intended format of the json file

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
    
    """

    # ----------
    # JSON Schema to validate the file
    schema = {
        # Requires objects and a minimum of 5 properties
        "type": "object",
        "minProperties": 5,
        
        # Required Properties (4)
        "required": ["name", "income", "expenseCategoryNumber", "expenseCategoryList"],
        "properties": {
            "name": {"type": "string", "minLength": 1},
            "income": {"type": "number", "exclusiveMinimum": 0, "multipleOf": 0.01},
            "expenseCategoryNumber": {"type": "integer", "minimum": 1},
            
            "expenseCategoryList": {
                
                # Requires an array (python list)
                "type": "array",
                
                # DB
                "items": {"type": "string", "minLength": 1, "pattern": r"^(?!(?:name|income)$)(?:[A-Z]|[^A-Za-z\s])[^A-Z\s]*$"},

                # JF
                # each item in the list must be unique
                "uniqueItems": True
            }
        },
        
        # DB
        # Extra keys are categories. A category can be empty after an expense is deleted.
        "patternProperties": {
            r"^(?!(?:name|income)$)(?:[A-Z]|[^A-Za-z\s])[^A-Z\s]*$": {
                "type": "object",
                "propertyNames": {"pattern": r"^[^A-Z\s]+$"},
                "additionalProperties": {"type": "number", "exclusiveMinimum": 0, "multipleOf": 0.01}
            }
        },
        "additionalProperties": False
    # JF
    }

    # ----------
    # try block to validate the imported file
    try:

        # Uses the os file dialog to open a file, default directory is the current directory where file is run
        fileName = filedialog.askopenfilename(initialdir = os.getcwd(), title = "Select a JSON File", filetypes = (("JSON file","*.json*"), ("All Files", ".*")))

        # DB
        if not fileName:
            return False, None, None

        # JF
        # ----------
        # Opens the file in read mode
        # DB
        with open(fileName, "r", encoding="utf-8") as f:

            # JF
            # ----------
            # Checks for duplicate keys in the json file

            def checkDuplicateKeys(pairs):
                
                data = {}
                # Gets key and value in pairs from json file
                for key, value in pairs:
                    
                    # Checks for duplicate keys
                    if key in data:
                        errorMessage = f"Duplicate key: {key}"
                        raise ValueError(errorMessage)

                    # Adds the key and value to data if there is no duplicate key
                    data[key] = value

                return data
            
            # ----------
            
            # Read the json file and set it to a variable data, and checks for duplicate keys
            data = json.loads(f.read(), object_pairs_hook=checkDuplicateKeys)

            # JSON Schema validate to match the valid schema
            validate(instance=data, schema=schema)

            # ----------
            # Check for non-matching expense category number and length of expense category list

            if data["expenseCategoryNumber"] != len(data["expenseCategoryList"]):
                
                # Raises a ValueError if the numbers do not match
                sampleList = [x for x in data["expenseCategoryList"]]
                errorMessage = f"Required: expenseCategoryNumber == len(expenseCategoryList):\n({data['expenseCategoryNumber']}) != ({len(data['expenseCategoryList'])})\nexpenseCategoryList: {sampleList}"
                raise ValueError(errorMessage)

            # ----------
            # Checks each value in expenseCategoryList and raises error if they are not in data dictionary keys
            
            specialCategories = ["name", "income", "expenseCategoryNumber", "expenseCategoryList"]
            
            for x in data["expenseCategoryList"]:
                # Raises a ValueError if the entry is not found in the dictionary keys
                if x not in data.keys():
                    errorMessage = f"{x} - Not found in the dictionary keys"
                    raise ValueError(errorMessage)
                
            # ----------
            # Checks each value if they have the same name in specialCategories - prevents confusing names with special names
                if x.lower() in [y.lower() for y in specialCategories]:
                    errorMessage = f"{x} - Cannot be the same name as a special category:\n{specialCategories}"
                    raise ValueError(errorMessage)
                
            # ----------
            # Check for values in expenseCategoryList that are not in dictionary data keys
            
            for x in data.keys():
                if x not in specialCategories and x not in data["expenseCategoryList"]:
                    errorMessage = f"{x} - Not found in the expenseCategoryList"
                    raise ValueError(errorMessage)

            # ----------
            # Valid JSON is returned as python dictionary, variable: data
            # DB
            return True, data, fileName

    # JF
    # ----------
    # Error Message Window for no file selected
    except TypeError:
        errorMessage = ["No File was selected"]
        error_message_window(self, errorMessage)
        # DB
        return False, None, None
    
    # JF
    # ----------
    # Error Message Window for a file not found
    # DB
    except OSError as error:
        errorMessage = [str(error)]
        # JF
        error_message_window(self, errorMessage)
        # DB
        return False, None, None
    
    # JF
    # ----------
    # Error Message Window for invalid json syntax
    except json.JSONDecodeError as e:
        errorMessage = [f"JSON Syntax error:\n{e.msg} (line {e.lineno}, column {e.colno})"]
        error_message_window(self, errorMessage)
        # DB
        return False, None, None

    # JF
    # ----------
    # Error Message Window for invalid json schema
    except jsonschema.exceptions.ValidationError as e:
        errorMessage = [f"JSON Schema error:\n{e.message}"]
        error_message_window(self, errorMessage)
        # DB
        return False, None, None
    
    # JF
    # ----------
    # Error Message Window for ValueError
    except ValueError as e:
        error_message_window(self, [f"{e}".replace("\n", "\n")])
        # DB
        return False, None, None

# JF
# --------------------

def error_message_window(self, totalErrorMessages):
    """
    The purpose of this function is to display an error message window to the user
        with details of the errors that need to be corrected

    """

    # ----------    
    # Creates the Error Window

    error_window = Toplevel(self)
    error_window.title("Error Message")
    error_window.geometry("1000x500")

    # ----------
    # Error Window Text
    
    tk.Label(error_window, text="\nERROR").pack(pady=5)
    tk.Label(error_window, text="Error Messages:").pack(pady=5)
    
    # ----------
    # Outputs all Feedback Messages
    for x in totalErrorMessages:
        tk.Label(error_window, text = x).pack(pady=5)

    # ----------
    # Close Window Button

    tk.Label(error_window, text=f"\n").pack(pady=5)
    tk.Button(error_window, text="Close", command=lambda: error_window.destroy()).pack(pady=10)
    
    # Enter/Return Keybind also works to close the window
    error_window.bind("<Return>", lambda event: error_window.destroy())

# --------------------

def calc_balance(income, expenses):
    """
    The purpose of this function is to calculate the total balance by subtracting expenses from income

    """

    # Calculates the balance
    balance = income - expenses

    # Returns the balance
    return balance

# --------------------

def financial_status(balance):
    """
    The purpose of this function is the return a message, depending on the balance

    """

    # Break Even Message - balance is 0
    if balance == 0:
        return 'You are breaking even.'

    # Saving Money Message - balance is positive
    elif balance > 0:
        return 'Great! You are saving money!'

    # Overspending Money Message - balance is negative
    else:
        return '**WARNING** You are overspending!'

# --------------------
