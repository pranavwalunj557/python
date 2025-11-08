# Assignment 3: Basic File Handling in Python (Simple Version)

# Read data from the input file
student_scores = {}

try:
    with open("students_scores.txt", "r") as file:
        for line in file:
            name, score = line.strip().split(",")
            student_scores[name] = float(score)
except FileNotFoundError:
    print("Error: Input file not found.")

# Calculate average score
if len(student_scores) > 0:
    total = sum(student_scores.values())
    average_score = total / len(student_scores)
else:
    average_score = 0

# Write data to the new output file
with open("students_scores_output.txt", "w") as file:
    file.write("Student Name,Score\n")
    for name, score in student_scores.items():
        file.write(f"{name},{score}\n")
    file.write(f"\nAverage Score: {average_score:.2f}\n")

print("✅ Data processed successfully!")
print("Output saved in 'students_scores_output.txt'")
