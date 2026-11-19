# --------------------

# Justin Fu

# CSE-1010-807

# CSE-1010 BudgetBuddy
# functions_budget.py

# 2026-11-15

# --------------------

# Imports math function to check for NaN or infinity floats
import math

def get_validate_numbers(userInputValue, inputType):

    try:
        if inputType == "integer":
            integerValue = int(userInputValue)
        else:
            integerValue = float(userInputValue)

        if not math.isinf(integerValue) and not math.isnan(integerValue):
            if integerValue > 0:
                return True, "Valid Input"
            else:
                return False, f"{inputType} must be positive"
        else:
            return False, f"{inputType} cannot be a inf or NaN value"
    except:
        return False, f"Invalid {inputType}"

def validate_numbers(incomeEntry, expenseGroceryEntry, expenseCarEntry):

    validateIntegersList = [[incomeEntry, "integer"], [expenseGroceryEntry,"float"], [expenseCarEntry, "float"]]
    
    errorMessages = []
    
    isNumbersValid = True
    for x in validateIntegersList:
        validStatus, message = get_validate_numbers(x[0], x[1])
        errorMessages.append(message)
        if validStatus == False:
            isNumbersValid = False

    return isNumbersValid, errorMessages

# --------------------

def getUserInputSplitString(inputMessage):
    """
    The purpose of this function is to handle the user input
    and validate it into a string userInputType
    and an float userInputExpense.

    """

    # Sets a while loop until a valid input is received
    while True:
    
    # -----

        # Asks for the User Input and splits it into a float
        userInput = str(input(inputMessage))
        userInput = userInput.split()
        
        # Checks if the length of the user input string is exactly 2
        if len(userInput) == 2:
            try:
                
                # Gets the user input type string variable and a float value for the user input expense variable
                userInputExpense = float(userInput[1])
                userInputType = userInput[0]

                # Checks for infinity or Nan values
                if not math.isinf(userInputExpense) and not math.isnan(userInputExpense):
                    
                    # Checks for negative or zero values
                    if userInputExpense > 0:

                        # Returns validated input
                        # The input type and expense is in a tuple, type is a string, expense is an float
                        return (userInputType, userInputExpense)

    # -----
    # Error Handling

                    # Error Message for negative values or zero value
                    else:
                        print("Input a valid positive float input: \"Type Expense\"\n")

                # Error Message for inf or NaN values
                else:
                    print("Input a valid input: \"Type Expense\" - No infinity or NaN values\n")
        
            # Error Message in case of ValueError where the second entry of the list is not a valid float
            except:
                print("Type in a valid input: \"Type Expense\"")
                print("Type must be a string and Expense must be an float\n")
                

        # Error Message in case of the list length does not match exactly 2
        else:
            print("Type in a valid input: \"Type Expense\"")
            print("Type must be a one string and Expense must be one float, seperated by a space\n")

# --------------------

def calc_balance(income, expenses):

    balance = income - expenses

    return balance

# --------------------

def financial_status(balance):

    if balance == 0:
        print('You are breaking even.')

    elif balance > 0:
        print('Great! You are saving money!')

    else:
        print('**WARNING** You are overspending!')

    print(f'Balance: ${balance:.2f}\n')

# --------------------
