
def calculate_marks(marks):

    if len(marks) == 0:
        return None

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    return average, highest, lowest


student_marks = [85, 90, 75, 95, 80]

result = calculate_marks(student_marks)

if result is None:
    print("No marks available!")
else:
    average, highest, lowest = result

    print("Student Marks:", student_marks)
    print("Average:", average)
    print("Highest:", highest)
    print("Lowest:", lowest)
