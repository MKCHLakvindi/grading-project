def get_marks():
    try:
        marks = int(input("Enter your marks (0-100): "))
        if 0 <= marks <= 100:
            return marks
        else:
            print("Marks should be between 0 and 100.")
            return None
    except ValueError:
        print("Invalid input! Please enter a number.")
        return None

def assign_grade(marks):
    if marks >= 75:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 55:
        return "C"
    elif marks >= 35:
        return "S"
    else:
        return "F"

while True:
    marks = get_marks()
    if marks is not None:
        grade = assign_grade(marks)
        print("Your grade is:", grade)
        break
