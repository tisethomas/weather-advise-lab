"""
Tise Thomas
COP1000-4
Lab: Gender Check
"""

def get_gender_and_age_message(gender, age):
    if gender.lower() == "female":
        if age < 18:
            return "A female of this age would be considered a girl."
        else:
            return "A female of this age would be considered a woman."
    elif gender.lower() == "male":
        if age < 18:
            return "A male of this age would be considered a boy."
        else:
            return "A male of this age would be considered a man."
    else:
        return "Error: Invalid entry for gender."

def main():
    try:
        gender = input("Enter gender (male/female): ")
        age = int(input("Enter age: "))

        if age < 0:
            print("Error: Age must be a non-negative integer.")
        else:
            message = get_gender_and_age_message(gender, age)
            print(message)
    except ValueError:
        print("Error: Invalid entry for age. Please enter a valid integer.")

if __name__ == "__main__":
    main()
