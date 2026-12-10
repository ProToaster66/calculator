"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide

def validation(text):
    if text == "":
        return None
    try: 
        intvalue = int(text)
        return intvalue
    except ValueError:
        pass
    try: 
        floatvalue = float(text)
    except ValueError:
        return None
    return floatvalue


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    operationInp = operation #.strip(" ")
    #a_text = a_text.strip(" ")
    #b_text = b_text.strip(" ")

    operationsList = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}

    if operationInp not in operationsList: 
        return ("ERROR", "", "UNKNOWN_OPERATION")

    valueA = validation(a_text)
    valueB = validation(b_text)

    issue = 0


    if valueA is None:
        issue = 1
    if valueB is None:
        issue = 1

    if issue == 1:
        return ("ERROR", "", "INVALID_NUMBERs") 

    if operation == "divide" and valueB == 0 or valueA == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO") 

    result = operationsList[operationInp](valueA, valueB)
    return ("OK", result, "")
    #raise NotImplementedError("Complete process_calculation for the coursework")
