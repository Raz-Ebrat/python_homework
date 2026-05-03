
# Task 3: List Comprehensions Practice

import csv

# Read the contents of ../csv/employees.csv into a list of lists
with open("../csv/employees.csv", mode="r") as file:
    reader = csv.reader(file)
    employees = list(reader)

# Create a list of employee full names.
# employees[1:] skips the heading/header row.
employee_names = [
    employee[1] + " " + employee[2]
    for employee in employees[1:]
]

print(employee_names)

# Create another list that includes only names containing the letter "e".
names_with_e = [
    name
    for name in employee_names
    if "e" in name
]

print(names_with_e)
