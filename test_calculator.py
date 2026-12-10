from calculator import add, subtract, multiply, divide, circleArea

def test_circleArea():
	assert circleArea(-4) == "Error"

def test_add():
	assert add(2, 3) == 5

def test_divide():
	assert divide(6, 2) == 3

def test_multiply():
	assert multiply(3, 2) == 6

def test_subtract():
	assert subtract(10, 6) == 4

def test_divide_uneven():
	#arrange
	a, b = 5, 2
	#act
	result = divide(a, b)
	#assert
	assert result == 2.5

def test_divide_zero():
	assert divide(6, 0) == "ERROR"

def test_add_negative():
	assert add(-8, 4) == -4

def test_add_decimal():
	assert add(2.5, 5.5) == 8

def test_whitespace():
	assert subtract( 10 , 5 ) == 5

