# Student Performance Analysis

names = []
marks = []

for i in range(10):
    name = input("Enter student name: ")
    mark = float(input("Enter student marks: "))

    names.append(name)
    marks.append(mark)

topper_index = marks.index(max(marks))
lowest_index = marks.index(min(marks))

average = sum(marks) / len(marks)

above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

print("\n--- Student Performance Report ---")
print("Topper:", names[topper_index])
print("Highest Marks:", marks[topper_index])
print("Lowest Scorer:", names[lowest_index])
print("Lowest Marks:", marks[lowest_index])
print("Class Average:", average)
print("Students Above Average:", above_average)