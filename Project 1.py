# Empty list
empty_list = []
print(empty_list)

# Student marks
marks = [85, 72, 90, 66, 78]
print("Student Marks:", marks)

# Repeat a list
print("Repeated List:", [10, 20, 30] * 2)

# Length
print("Number of marks:", len(marks))

# Indexing
print("First mark:", marks[0])
print("Last mark:", marks[-1])

# Slicing
print("First three marks:", marks[:3])

# Reverse list
print("Reversed marks:", marks[::-1])

# Marks with same first and last digit
count = 0
same_marks = []

for mark in [88, 72, 99, 65, 77]:
    text = str(mark)
    if text[0] == text[-1]:
        same_marks.append(mark)
        count += 1

print("Marks with same first and last digit:", same_marks)
print("Count:", count)

# Sum and average
total = sum(marks)
average = total / len(marks)

print("Total:", total)
print("Average:", average)

# Sort list
marks.sort()

print("Smallest mark:", marks[0])
print("Largest mark:", marks[-1])

# Final summary
print("\n--- Student Marks Summary ---")
print("Sorted Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Lowest:", marks[0])
print("Highest:", marks[-1])