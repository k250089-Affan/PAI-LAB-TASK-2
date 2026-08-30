course_a = {301, 302, 303, 304}
course_b = {303, 304, 305, 306}

both = course_a & course_b

only_a = course_a - course_b

only_b = course_b - course_a

all_students = course_a | course_b


print("Students in both courses:", both)
print("Students only in Course A:", only_a)
print("Students only in Course B:", only_b)
print("All unique students:", all_students)