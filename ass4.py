# Assignment 4: CSV File Handling without external libraries (Simple Version)

# Read data from CSV file
students = []

try:
    with open("students.csv", "r") as file:
        lines = file.readlines()
        for line in lines[1:]:  # Skip header
            name, age, grade = line.strip().split(',')
            students.append((name, int(age), grade))
except FileNotFoundError:
    print("Error: File not found.")

print(f"lit: {students}")

# If file has data, process it
if students:
    student_count = len(students)
    total_age = sum(age for _, age, _ in students)

    # Find oldest and youngest students
    oldest_student = max(students, key=lambda x: x[1])
    youngest_student = min(students, key=lambda x: x[1])
    average_age = total_age / student_count

    # Write summary to output file
    with open("student_summary.txt", "w") as file:
        file.write(f"Number of students: {student_count}\n")
        file.write(f"Average age of students: {average_age:.2f}\n")
        file.write(f"Oldest student: {oldest_student[0]} (Age: {oldest_student[1]})\n")
        file.write(f"Youngest student: {youngest_student[0]} (Age: {youngest_student[1]})\n")

    print("✅ Data processed successfully!")
    print("Results saved in 'student_summary.txt'")

else:
    print("No student data found in file.")
