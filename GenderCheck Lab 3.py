"""
Tise Thomas
Gender Check Lab
2-20-24
COP1000-4
"""

print("""
        Gender Check!
        1.  Male
        2. Female
        Choose a number:
         """)

gender = input(int())
age= int(input("what is their age?"))


if gender == "1":
    if age < 18:
        print ("This person is considered a boy")
    else:
        print ("This person is considered a man")

elif gender == "2":
    if age < 18:
        print ("This person is considered a girl")
    else:
        print ("This person is considered a woman")
