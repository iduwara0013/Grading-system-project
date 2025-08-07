def get_mark():
    try:
        marks = int(input("Enter your mark: "))
        if marks > 0 and marks <= 100:
            return marks
        else:
            print("Error: Marks must be between 0 and 100.")
            exit()
    except ValueError:
        print("Error: Please enter a numeric value.")
        exit()

def assess_grade(marks):
    if marks >= 75:
        print("Your grade is A") 
    elif marks >= 65:
        print("Your grade is B")
    elif marks >= 55:
        print("Your grade is C")
    elif marks >= 35:
        print("Your grade is S")
    elif marks < 34:
        print("Your grade is F")

marks = get_mark()
grade = assess_grade(marks)