"""
Tise Thomas
While Loop Practice: Guessing Game
4-25-24
COP1000-4
"""
correct_number = 23
count = 0

print("Hello! Try to guess the correct number.")

guess = int(input())
while guess != correct_number:
    print ("Wrong number! Try again.")

    guess = int(input("Try again:"))
    count += 1

print ("The correct number is:" , str(correct_number) + ". Good Job")
