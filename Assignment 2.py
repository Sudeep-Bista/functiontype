# Task 1: The Grade Book
# Topic: Arithmetic & Comparison Operators
# Dictionary with student names and their exam marks
student_scores = {
    "Sudeep": [65, 70, 55],
    "Suman": [45, 50, 40]
}

# Choose one student
marks = student_scores["Sudeep"]

# Calculate average
average = sum(marks) / len(marks)

# Check if average is >= 60
# print(average >= 60)

if average >= 60:
    print(True)
else:
    print(False)

# Task 2: Inventory Manager
# Topic: Membership & Logical Operators

# Dictionary with stock items
stock = {
    "apples": 10,
    "bananas": 2,
    "oranges": 0
}

# Check if "pears" is in the dictionary
print("pears" in stock)
# if "preas" in stock:
#     print(True)
# else:
#     print(False)

# Check if bananas exist and quantity is less than 5
if "bananas" in stock and stock["bananas"] < 5:
    print("Time to restock bananas!")


# Task 3: Simple Login System
# Topic: Assignment & Identity Operators

# Initial users dictionary
users = {"admin": "1234"}

# Step 1: Add a new user using assignment
users["teacher"] = "password789"

# Step 2: Input variables
input_user = "teacher"
input_pass = "password789"

# Step 3: Access Granted check
if input_user in users and users[input_user] == input_pass:
    print("Access Granted")

