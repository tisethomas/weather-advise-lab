"""
Tise Thomas
Lab 22 Lists of Lists
4-8-24
COP1000-4
"""

import csv

def read_student_records(filename):
    student_records = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            student_records.append(row)
    return student_records

def print_student_averages(student_records):
    for record in student_records:
        grades = [int(grade) for grade in record[1:]]
        average = round(sum(grades) / len(grades))
        print(f"{record[0]} - Average: {average}")

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

filename = "COP1000_test.csv"
student_records = read_student_records(filename)
print_student_averages(student_records)
for record in student_records:
    grades = [int(grade) for grade in record[1:]]
    average = round(sum(grades) / len(grades))
    grade = calculate_grade(average)
    print(f"{record[0]} - Grade: {grade}")
