#   Task 1: Create a Dictionary of Student Marks


# 1. Create a dictionary where student names are keys and their marks are values.
student_marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "Diana": 88,
    "Evan": 95
}
# 2. Ask the user to input a student's name.
student_name = input("Enter a student's name: ")
# 3. & 4. Retrieve and display the corresponding marks, or display an appropriate message if not found.
if student_name in student_marks:
    print(f"Marks for {student_name}: {student_marks[student_name]}")
else:
    print(f"Error: Student '{student_name}' not found in the records.")



    #      Task   2: Demonstrate List Slicing 

    # 1. Create a list of numbers from 1 to 10.
original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 2. Extract the first five elements from the list.
extracted_list = original_list[:5]
# 3. Reverse these extracted elements.
reversed_list = extracted_list[::-1]
# 4. Print the output to match the expected format
print(f"Original list: {original_list}")
print(f"Extracted first five elements: {extracted_list}")
print(f"Reversed extracted elements: {reversed_list}")