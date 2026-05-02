################################################################################
# IITM Assignment - Python Dictionary Practice
# Date: 2026-02-15
# Instructions: Complete the following tasks using Python dictionaries.
#
#  students_info = {
#    "Aarav": {"age": 20, "major": "Computer Science", "gpa": 3.8},
#    "Bhavya": {"age": 22, "major": "Mathematics", "gpa": 3.4},
#    "Chirag": {"age": 19, "major": "Physics", "gpa": 3.9},
#    "Divya": {"age": 21, "major": "Biology", "gpa": 3.7},
#    "Esha": {"age": 23, "major": "Chemistry", "gpa": 3.5}
# }
#
# 1. What is Aarav's major? Write the Python code to get it.
# 2. How old is Chirag? Write the Python code to find his age.
# 3. Get Bhavya's GPA using Python.
# 4. Add a new student "Farhan" with age 24, major "Engineering", and GPA 3.6.
# 5. Update Divya's GPA to 3.9.
# 6. Write Python code to list all the student names.
# 7. Write Python code to find the average GPA of all students.
# 8. Remove Esha from the dictionary.
# 9. Check if "Gaurav" is in the dictionary.
################################################################################

students_info = {
    "Aarav": {"age": 20, "major": "Computer Science", "gpa": 3.8},
    "Bhavya": {"age": 22, "major": "Mathematics", "gpa": 3.4},
    "Chirag": {"age": 19, "major": "Physics", "gpa": 3.9},
    "Divya": {"age": 21, "major": "Biology", "gpa": 3.7},
    "Esha": {"age": 23, "major": "Chemistry", "gpa": 3.5}
}

# 1. What is Aarav's major? Write the Python code to get it.
aarav_major = students_info["Aarav"]["major"]
print(f"Aarav's major is: {aarav_major}")

# 2. How old is Chirag? Write the Python code to find his age.
chirag_age = students_info["Chirag"]["age"]
print(f"Chirag is {chirag_age} years old.")

# 3. Get Bhavya's GPA using Python.
bhavya_gpa = students_info["Bhavya"]["gpa"]
print(f"Bhavya's GPA is: {bhavya_gpa}")

# 4. Add a new student "Farhan" with age 24, major "Engineering", and GPA 3.6.
students_info["Farhan"] = {"age": 24, "major": "Engineering", "gpa": 3.6}
student_names = list(students_info.keys())
print(f"Student names after adding Farhan: {student_names}")

# 5. Update Divya's GPA to 3.9.
print(f"Divya's GPA before update: {students_info['Divya']['gpa']} ")
students_info["Divya"]["gpa"] = 3.9
print(f"Divya's GPA after update: {students_info['Divya']['gpa']} ")

# 6. Write Python code to list all the student names.
student_names = list(students_info.keys())
print("Student names:", student_names)

# 7. Write Python code to find the average GPA of all students.
total_gpa = sum(student["gpa"] for student in students_info.values())
average_gpa = total_gpa / len(students_info)
print(f"The average GPA of all students is: {average_gpa:.2f}")

# 8. Remove Esha from the dictionary.
del students_info["Esha"]
print(f"Student names after removing Esha: {list(students_info.keys())}")

# 9. Check if "Gaurav" is in the dictionary.
is_gaurav_present = "Gaurav" in students_info
print(f"Is Gaurav present in the dictionary? {is_gaurav_present}")
