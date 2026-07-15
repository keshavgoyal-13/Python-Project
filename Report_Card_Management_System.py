# Student Report Card Generator

# 1. Input Student Details
student_name = input("Enter Student Name: ")
roll_number = input("Enter Roll Number: ")
grade_class = input("Enter Class/Grade: ")

print("\n--- Enter Marks (out of 100) ---")
subjects = ["Maths", "Science", "English", "History", "Computer Science"]
marks = {}

# 2. Collect Marks
for subject in subjects:
    while True:
        try:
            score = float(input(f"Enter marks for {subject}: "))
            if 0 <= score <= 100:
                marks[subject] = score
                break
            else:
                print("Marks should be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# 3. Calculations
total_marks = sum(marks.values())
max_marks = len(subjects) * 100
percentage = (total_marks / max_marks) * 100

# Determine Grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F (Fail)"

# 4. Generate Report Card Display
print("\n" + "="*40)
print(f"{'REPORT CARD':^40}")
print("="*40)
print(f"Name: {student_name:<20} Roll No: {roll_number}")
print(f"Class: {grade_class}")
print("-"*40)
print(f"{'Subject':<25} | {'Marks Obtained':<12}")
print("-"*40)

for subject, score in marks.items():
    print(f"{subject:<25} | {score:<12}")

print("-"*40)
print(f"Total Marks: {total_marks}/{max_marks}")
print(f"Percentage:  {percentage:.2f}%")
print(f"Final Grade: {grade}")
print("="*40)