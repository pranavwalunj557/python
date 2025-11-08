# Assignment 2: Basic Data Manipulation using Lists

# Step 1️⃣: Define data lists
students = ["Alice", "Bob", "Charlie", "David", "Eva"]
scores = [88, 42, 79, 95, 33]

print("=== Original Data ===")
for i in range(len(students)):
    print(f"{students[i]} : {scores[i]}")
print()

# Step 2️⃣: Sort students by score (descending)
sorted_students_scores = sorted(zip(students, scores), key=lambda x: x[1], reverse=True)
sorted_students = [s for s, _ in sorted_students_scores]
sorted_scores = [sc for _, sc in sorted_students_scores]

print("=== Sorted Students by Score (High to Low) ===")
for s, sc in sorted_students_scores:
    print(f"{s}: {sc}")
print()

# Step 3️⃣: Find highest and lowest exam scores
highest_score = max(scores)
lowest_score = min(scores)

highest_scorers = [students[i] for i in range(len(scores)) if scores[i] == highest_score]
lowest_scorers = [students[i] for i in range(len(scores)) if scores[i] == lowest_score]

print("=== Score Analysis ===")
print(f"Highest Score: {highest_score} ({', '.join(highest_scorers)})")
print(f"Lowest Score: {lowest_score} ({', '.join(lowest_scorers)})\n")

# Step 4️⃣: Calculate average score
average_score = sum(scores) / len(scores)
print(f"Average Score of Class: {average_score:.2f}\n")

# Step 5️⃣: Determine number of students who passed (above 50)
passing_threshold = 50
passed_students = [students[i] for i in range(len(scores)) if scores[i] > passing_threshold]
number_passed = len(passed_students)

print("=== Pass Result ===")
print(f"Number of Students Passed: {number_passed}")
print(f"Students who passed: {', '.join(passed_students)}")

print("\n✅ Data manipulation completed successfully!")
