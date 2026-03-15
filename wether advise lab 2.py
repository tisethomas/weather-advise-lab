"""
Tise Thomas
2/7/24
Weather Advise Program

Inputs: answer type of weather

Outputs:advise based on user's info
"""
print("""
        Weather Advise !
        1. Sunny
        2. Cloudy
        3. Rainy
        4. High Pollen
        Chose a number:
        """)
answer = input()
if answer == "1":
    print ("It's sunny. Go to the beach!")
elif answer == "2":
    print ("It's cloudy. Bring a raincoat in case!")
elif answer == "3":
    print ("It's rainy. Make sure to take an umbrella!")
elif answer == "4":
    print ("Stay inside!")
print("Have a nice day! :)")
