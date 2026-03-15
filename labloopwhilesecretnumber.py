"""
Tise Thomas
Lab: while loop secret number
2-26-24
COP1000-4
"""

secret_number = 777
count = 0
print(
"""
+================================+
| Welcome to my game!    |
| Enter an integer number        |
| and guess what number I've     |
| picked for you.                |
| So, what is the secret number? |
+================================+
""")
#capture the user's secret input
guess = int(input())
while guess != secret_number:
    #respond to the user - troll the user if they're wrong
    print ("You're stuck in my loop")
    #Q: how do you prevent this loop from being infinite?
    #A: let the user try again
    
    count += 1
guess == secret_number
print ("Well done, you are now free.")
print("The secret number is:", str(secret_number) + ". Good work!")
print ("You made", count-1, "wrong guesses")

