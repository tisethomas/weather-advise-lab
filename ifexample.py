"""
Tise Thomas
Lab: Gender Check
2-17-24
COP1000-4
"""
print ('Is the person male or female?')
answer = input ('Is this person a male or female?')
print ("You said" , answer)
print ("What is their age?")
age = input()

gender = input()

if answer == 'male' :
    if age > 18:
        print ('This person would be considered a boy!')
    if age < 18:
        print ('This person would be considered a man!')
else:
    if answer == 'female':
     if age > 18:
        print ('This person would be considered a girl!')
    if age < 18:
        print ('This person would be considered a woman!')
