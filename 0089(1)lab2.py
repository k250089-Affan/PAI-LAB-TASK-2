students = {}

n = int(input("Number of students: "))

for i in range(n):
    name = input("Enter student name: ")

    math = float(input("Enter Math marks: "))
    english = float(input("Enter English marks: "))
    science = float(input("Enter Science marks: "))

    students[name] = [math, english, science]


averages = {}

for name in students:
    marks = students[name]

    average = sum(marks) / len(marks)

    averages[name] = average

    print(name, "average =", round(average, 2))


best_student = max(averages, key=averages.get)

print("\nHighest-performing student:")
print(best_student, "with average", round(averages[best_student], 2))


threshold = float(input("\nEnter average threshold: "))

print("\nStudents above the threshold:")

for name in averages:
    if averages[name] > threshold:
        print(name, "=", round(averages[name], 2))