"""
Tise Thomas
Wk 6 Practice
4-10-24
COP1000-4
"""
print("Exercise 1")
age = int(input("Hello! How old are you? "))
print("You are", age)

if age >= 0 and age <= 12:
    print("You are", age, "so you are classified as a child.")
elif age >= 13 and age <= 19:
    print("You are", age, "so you are classified as a teenager.")
else:
    print("You are", age, "so you are classified as an adult.")
