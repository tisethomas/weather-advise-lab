"""
Tise Thomas
While Loop Practice: Sum of Digits
4-25-24
COP1000-4
"""
user_num = input("Please enter a positive number: ")
total = sum(int(digit) for digit in user_num if digit.isdigit())
print("The sum of the digits of the number you entered is:", total)
