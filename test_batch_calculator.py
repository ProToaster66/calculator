from calculator import add, subtract, multiply, divide, circleArea
from batch_calculator import process_calculation

def test_unknown_operarion():
	assert process_calculation("multivide", 6, 2) == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number():
	assert process_calculation("divide", 10, "two") == ("ERROR", "", "INVALID_NUMBER")

def test_empty_number_inp():
	assert process_calculation("add", " ", 2) == ("ERROR", "", "INVALID_NUMBER")

def test_division_by_zero():
	assert process_calculation("divide", 6, 0) == ("ERROR", "", "DIVISION_BY_ZERO")

def test_error_priority():
	assert process_calculation("divibe", 0, " ") == ("ERROR", "", "UNKNOWN_OPERATION")
