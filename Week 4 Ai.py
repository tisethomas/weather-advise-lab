"""
Tise Thomas
Wk 4 A.I
2-18-24

Built-in functions:
1. input ()
2. float ()
3. print ()

Number of arguments:
1. input () has 0 arguments
2. float () has 1 argument
3. print () has 0  or more arguments

Returm types:
1. input () return type is str (string)
2. float () return type is float
3. print () has no return type

Inpact on the function:
1. input (): returns a string from any value from the input that needs to be converted to the desired type of number operation
2. float (): returns a floating-point represention of the certain argument or return it as it is if the argument's already a float
3. print (): does not return any value but can pass multiple values to print, seperated by commas

Nested funtions:
There are no nested functions, each function is independent

Variables :
1. 'num1'
2. 'num2'
Data type for both variables is 'float'

Naming standard:
Camel case

Variable name analysis:
1. 'num1' & 'num2' are variables short for "number 1" and "number 2" they represent the two input functions entered by the user
2. 'exponential_result' means that it holds the result of the exponentiation operation of what the user inputs

Literals:
1. Numeric literals
2. String literals
"""
# Input two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform arithmetic operations
sum_result = num1 + num2
difference_result = num1 - num2
product_result = num1 * num2
quotient_result = num1 / num2
remainder_result = num1 % num2
exponential_result = num1 ** num2

# Display the results
print("\nResults:")
print(f"Sum: {num1} + {num2} = {sum_result}")
print(f"Difference: {num1} - {num2} = {difference_result}")
print(f"Product: {num1} * {num2} = {product_result}")
print(f"Quotient: {num1} / {num2} = {quotient_result}")
print(f"Remainder: {num1} % {num2} = {remainder_result}")
print(f"Exponential: {num1} ** {num2} = {exponential_result}")
