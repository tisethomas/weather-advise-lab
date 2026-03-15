"""
Tise Thomas
Lab: Dictionaries
4/22/24
COP1000-4
"""

"""
name
date
"""
# Create a dictionary for English to Spanish translations
english_to_spanish = {
    "hello": "hola",
    "goodbye": "adiós",
    "thank you": "gracias",
    "please": "por favor",
    "yes": "sí",
    "no": "no",
}

# Prompt the user to enter an English word
while True:
    print("Enter an English word to translate (or 'q' to quit):")
    word = input("> ").lower()

    if word == 'q':
        break
    else:
        print("Would you like to enter a new term? Type in Y/N")
        new_word = input ("Would you like to enter a new term? Type in Y/N")
        if new_word == 'Y':
            new_translation = input(f"Enter the Spanish translation for '{word}': ")
            english_to_spanish[word] = new_translation
            print(f"The term '{word}' has been added with the translation '{new_translation}'.")
        if new_word != 'Y':
            print ("You selected N, please enter a valid word.")
    # Check if the word exists in the dictionary
    if word in english_to_spanish:
        # If the word exists, print its Spanish translation
        translation = english_to_spanish[word]
        print(f"The Spanish translation of '{word}' is '{translation}'.")
    else:
        # If the word doesn't exist, notify the user
        print(f"Sorry, '{word}' is not in the dictionary.")

        
