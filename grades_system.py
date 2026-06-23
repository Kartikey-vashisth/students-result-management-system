from flask import Flask, render_template, request
student_records = {}


def calculate_result(maths, hindi, english, science):
    total = maths + hindi + english + science
    percentage = (total / 400) * 100

    # Pass / Fail
    if all(mark >= 33 for mark in [maths, hindi, english, science]):
        result = "Pass"
    else:
        result = "Fail"

    # Grade
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    # Division
    if percentage >= 60:
        division = "1st Division"
    elif percentage >= 50:
        division = "2nd Division"
    elif percentage >= 40:
        division = "3rd Division"
    elif percentage >= 33:
        division = "4th Division"
    else:
        division = "Fail"

    # Remark
    if percentage >= 90:
        remark = "OUTSTANDING"
    elif percentage >= 75:
        remark = "VERY GOOD"
    elif percentage >= 60:
        remark = "GOOD"
    elif percentage >= 45:
        remark = "AVERAGE"
    else:
        remark = "NEEDS IMPROVEMENT"

    if result == "Fail":
        grade = "F"
        division = "Fail"
        remark = "NEEDS IMPROVEMENT"

    return {
        "total": total,
        "percentage": percentage,
        "result": result,
        "grade": grade,
        "division": division,
        "remark": remark,
    }


def add_student():
    print("\nADD STUDENT")

    name = input("Enter Student Name: ")
    roll_no = input("Enter Roll Number: ")
    student_class = input("Enter Class: ")

    maths = int(input("Maths Marks: "))
    hindi = int(input("Hindi Marks: "))
    english = int(input("English Marks: "))
    science = int(input("Science Marks: "))

    result_data = calculate_result(maths, hindi, english, science)

    student_records[roll_no] = {
        "name": name,
        "class": student_class,
        "maths": maths,
        "hindi": hindi,
        "english": english,
        "science": science,
         **result_data
    }

    print(f"\nStudent {name} added successfully!")


def display_student():
    roll_no = input("Enter Roll Number: ")

    if roll_no not in student_records:
        print("Student not found!")
        return

    student = student_records[roll_no]

    print("\n" + "=" * 50)
    print("REPORT CARD")
    print("=" * 50)

    print(f"Name      : {student['name']}")
    print(f"Roll No   : {roll_no}")
    print(f"Class     : {student['class']}")

    print("\nSubject Marks")
    print("-" * 50)

    print(f"Maths     : {student['maths']}")
    print(f"Hindi     : {student['hindi']}")
    print(f"English   : {student['english']}")
    print(f"Science   : {student['science']}")

    print("-" * 50)

    print(f"Total     : {student['total']}")
    print(f"Percentage: {student['percentage']:.2f}%")
    print(f"Average   : {student['average']:.2f}")
    print(f"Highest   : {student['highest']}")
    print(f"Lowest    : {student['lowest']}")

    print("\nResult Information")
    print("-" * 50)

    print(f"Result    : {student['result']}")
    print(f"Grade     : {student['grade']}")
    print(f"Division  : {student['division']}")
    print(f"Rank      : {student['rank']}")
    print(f"Remark    : {student['remark']}")

    print("=" * 50)


def display_all_students():
    if not student_records:
        print("No students found.")
        return

    print("\nALL STUDENTS")
    print("-" * 50)

    for roll_no, student in student_records.items():
        print(
            f"Roll No: {roll_no} | "
            f"Name: {student['name']} | "
            f"Grade: {student['grade']} | "
            f"Result: {student['result']}"
        )


def update_student():
    roll_no = input("Enter Roll Number: ")

    if roll_no not in student_records:
        print("Student not found!")
        return

    student = student_records[roll_no]

    print(f"\nUpdating marks for {student['name']}")

    maths = int(input("New Maths Marks: "))
    hindi = int(input("New Hindi Marks: "))
    english = int(input("New English Marks: "))
    science = int(input("New Science Marks: "))

    result_data = calculate_result(maths, hindi, english, science)

    student.update({
        "maths": maths,
        "hindi": hindi,
        "english": english,
        "science": science,
        **result_data
    })

    print("Student record updated successfully!")


def delete_student():
    roll_no = input("Enter Roll Number: ")

    if roll_no in student_records:
        del student_records[roll_no]
        print("Student deleted successfully!")
    else:
        print("Student not found!")


def main():
    while True:
        print("\n" + "=" * 50)
        print("STUDENT RESULT MANAGEMENT SYSTEM")
        print("=" * 50)

        print("1. Add Student")
        print("2. Display Student Report Card")
        print("3. Display All Students")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_student()

        elif choice == "3":
            display_all_students()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using the system.")
            break

        else:
            print("Invalid choice! Please try again.")
main()