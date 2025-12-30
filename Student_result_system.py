# Student Result Management System
# This program calculates total marks, percentage, and grade using functions
def enter_marks():
     # Taking marks of 5 subjects from user
    s1 = int(input("Enter marks of subject 1 (0–100): "))
    if s1 < 0 or s1 > 100:
        print("Invalid marks! Enter between 0 and 100.")
        return 0
    s2 = int(input("Enter marks of subject 2 (0–100): "))
    if s2 < 0 or s2 > 100:
        print("Invalid marks! Enter between 0 and 100.")
        return 0
    s2 = int(input("Enter marks of subject 2 (0–100): "))
    if s2 < 0 or s2 > 100:
        print("Invalid marks! Enter between 0 and 100.")
        return 0
    s3 = int(input("Enter marks of subject 3 (0–100): "))
    if s3 < 0 or s3 > 100:
        print("Invalid marks! Enter between 0 and 100.")
        return 0

    s4 = int(input("Enter marks of subject 4 (0–100): "))
    if s4 < 0 or s4 > 100:
        print("Invalid marks! Enter between 0 and 100.")
        return 0

    s5 = int(input("Enter marks of subject 5 (0–100): "))
    if s5 < 0 or s5 > 100:
        print("Invalid marks! Enter between 0 and 100.")
        return 0

    total = s1 + s2 + s3 + s4 + s5
    return total

def calculate_percentage(total):
    # Calculating percentage
    return (total / 500) * 100


def assign_grade(percentage):
    # Assigning grade based on percentage
    if percentage >= 90:
        return 'A'
    elif percentage >= 80:
        return 'B'
    elif percentage >= 70:
        return 'C'
    elif percentage >= 60:
        return 'D'
    else:
        return 'F'

marks_entered = False
percentage_calculated = False
grade_assigned = False

obtained_marks = 0
percentage = 0
grade = ''

while True:
    print("1. Enter Student Marks ")
    print("2. Calculate Percentage ")
    print("3. Assign Grade ")
    print("4. Show Result ")
    print("5. Exit ")
    
    choice = int(input("Enter your choice : "))
    if choice == 1:
        obtained_marks = enter_marks()
        marks_entered = True
        print(f"The Total Marks obtained is {obtained_marks} out of 500")
    elif choice == 2:
        if marks_entered:
            percentage = calculate_percentage(obtained_marks)
            print(f"The percentage is {percentage}")
            percentage_calculated = True
        else:
            print("Enter the marks First")
    elif choice == 3:
        if percentage_calculated:
            grade = assign_grade(percentage)
            print(f"The grade is {grade}")
            grade_assigned = True
        else:
            print("Calculate percentage first")
    elif choice == 4:
        if grade_assigned:
            print("----- FINAL RESULT -----")
            print(f"Marks: {obtained_marks}/500")
            print(f"Percentage: {percentage:.2f}%")
            print(f"Grade: {grade}")
        else:
            print("The result is not ready yet")
    elif choice == 5:
        print("The program exited")
        break
    else:
        print("You entered Invalid choice")