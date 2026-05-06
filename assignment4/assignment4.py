import pandas as pd

# Task 1: Introduction to Pandas - Creating a DataFrame

# Step 1: Create a dictionary.
# A dictionary stores data as key-value pairs.
# Here, each key will become a column name in the DataFrame.
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"]
}

# Step 2: Convert the dictionary into a Pandas DataFrame.
# The test file expects this variable name exactly: task1_data_frame
task1_data_frame = pd.DataFrame(data)

# Step 3: Print the DataFrame to verify it was created correctly.
print(task1_data_frame)

# Add a new column
# Make a copy of the original DataFrame so we do not change task1_data_frame directly.
task1_with_salary = task1_data_frame.copy()

# Add a new column called Salary.
task1_with_salary["Salary"] = [70000, 80000, 90000]

# Print the new DataFrame to verify the Salary column was added.
print(task1_with_salary)


# Modify an existing column
# Make a copy of task1_with_salary so we do not change it directly.
task1_older = task1_with_salary.copy()

# Increase each person's age by 1.
task1_older["Age"] = task1_older["Age"] + 1

# Print the modified DataFrame to verify the Age column changed.
print(task1_older)


# Save the DataFrame as a CSV file
# index=False means do not include the DataFrame index numbers in the CSV file.
task1_older.to_csv("employees.csv", index=False)

# Task 2: Loading Data from CSV and JSON

# Read data from the CSV file created in Task 1.
# This loads employees.csv into a new DataFrame.
task2_employees = pd.read_csv("employees.csv")

# Print to verify the CSV file loaded correctly.
print(task2_employees)


# Create a JSON file with two additional employees.
# Each dictionary represents one employee.
additional_employees = [
    {
        "Name": "Eve",
        "Age": 28,
        "City": "Miami",
        "Salary": 60000
    },
    {
        "Name": "Frank",
        "Age": 40,
        "City": "Seattle",
        "Salary": 95000
    }
]

# Save the list of dictionaries into a JSON file.
# orient="records" means each row becomes one JSON object.
pd.DataFrame(additional_employees).to_json(
    "additional_employees.json", orient="records")


# Read data from the JSON file.
json_employees = pd.read_json("additional_employees.json")

# Print to verify the JSON file loaded correctly.
print(json_employees)


# Combine DataFrames.
# pd.concat joins the CSV employees and JSON employees into one DataFrame.
# ignore_index=True resets the row numbers to 0, 1, 2, 3, 4.
more_employees = pd.concat(
    [task2_employees, json_employees], ignore_index=True)

# Print to verify the combined DataFrame.
print(more_employees)

# Task 3: Data Inspection - Using head(), tail(), shape, and info()

# Use the head() method.
# .head(3) returns the first 3 rows of the DataFrame.
first_three = more_employees.head(3)

# Print the first three rows.
print(first_three)


# Use the tail() method.
# .tail(2) returns the last 2 rows of the DataFrame.
last_two = more_employees.tail(2)

# Print the last two rows.
print(last_two)


# Get the shape of the DataFrame.
# .shape returns a tuple: (number_of_rows, number_of_columns)
employee_shape = more_employees.shape

# Print the shape.
print(employee_shape)


# Use the info() method.
# .info() prints a summary showing column names, data types, and non-null counts.
more_employees.info()

# Task 4: Data Cleaning

# Create a DataFrame from dirty_data.csv.
dirty_data = pd.read_csv("dirty_data.csv")

# Print the dirty/original data.
print(dirty_data)


# Create a copy of dirty_data.
# We clean the copy so the original dirty_data stays unchanged.
clean_data = dirty_data.copy()


# Remove duplicate rows.
# inplace=True updates clean_data directly.
clean_data.drop_duplicates(inplace=True)

print(clean_data)


# Convert Age to numeric.
# errors="coerce" changes invalid values into NaN.
clean_data["Age"] = pd.to_numeric(clean_data["Age"], errors="coerce")

print(clean_data)


# Convert Salary to numeric.
# First replace known placeholder values with NaN.
# Then convert the column to numeric.
clean_data["Salary"] = clean_data["Salary"].replace(["unknown", "n/a"], pd.NA)
clean_data["Salary"] = pd.to_numeric(clean_data["Salary"], errors="coerce")

print(clean_data)


# Fill missing numeric values.
# Fill missing Age values with the mean age.
# Fill missing Salary values with the median salary.
clean_data["Age"] = clean_data["Age"].fillna(clean_data["Age"].mean())
clean_data["Salary"] = clean_data["Salary"].fillna(
    clean_data["Salary"].median())

print(clean_data)


# Convert Hire Date to datetime.
# errors="coerce" turns invalid dates into NaT.
clean_data["Hire Date"] = pd.to_datetime(
    clean_data["Hire Date"], errors="coerce")

# Fill missing/invalid dates with a valid replacement date.
# We use the most common date from the column.
clean_data["Hire Date"] = clean_data["Hire Date"].fillna(
    clean_data["Hire Date"].mode()[0])

print(clean_data)


# Strip extra whitespace and standardize Name and Department as uppercase.
# .str.strip() removes spaces before and after the text.
# .str.upper() changes the text to uppercase.
clean_data["Name"] = clean_data["Name"].str.strip().str.upper()
clean_data["Department"] = clean_data["Department"].str.strip().str.upper()

print(clean_data)
