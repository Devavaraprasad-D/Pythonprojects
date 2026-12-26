subjects = ["Maths", "Science", "English", "Computer"]

students = {
    "Abhi": [92, 88, 95, 97],
    "Bharath": [76, 81, 69, 85],
    "Mahesh": [35, 72, 66, 70],
    "Deva": [55, 48, 62, 58],
}

for name, marks in students.items():

    total = sum(marks)
    average = total / len(marks)

    if marks[0] < 40 or marks[1] < 40 or marks[2] < 40 or marks[3] < 40:
        grade = "F"
    elif average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    else:
        grade = "D"

    result = "FAIL" if grade == "F" else "PASS"

    print("\nName:", name)
    print("Maths:", marks[0])
    print("Science:", marks[1])
    print("English:", marks[2])
    print("Computer:", marks[3])
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)
    print("Result:", result)
    print("----------------------")