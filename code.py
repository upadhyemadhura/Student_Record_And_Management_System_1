# Student Record and Academic Management System - Unit 1
# Computational Thinking and Basic Programming
# Name: Chetan Gadikar | PRN: 2126UDSM1060 | Department: AI & DS

students = []

def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")

def read_number(prompt, minimum=0, maximum=100):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid number.")

def calculate_average(marks):
    return sum(marks) / len(marks) if marks else 0.0

def calculate_grade(average):
    # The brief does not prescribe grade bands. These are sample bands
    # and can be changed to match the trainer's grading policy.
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    return "F"

def add_student():
    print("\n--- Add Student ---")
    roll = read_non_empty("Roll number: ")
    if any(s["roll"] == roll for s in students):
        print("A record with this roll number already exists.")
        return

    name = read_non_empty("Student name: ")
    department = read_non_empty("Department: ").upper()
    semester = read_non_empty("Semester: ")

    count = int(read_number("Number of subjects: ", 1, 20))
    subjects, marks = [], []
    for index in range(count):
        subject = read_non_empty(f"Subject {index + 1}: ")
        mark = read_number(f"Marks in {subject} (0-100): ")
        subjects.append(subject)
        marks.append(mark)

    attendance = read_number("Attendance percentage (0-100): ")
    average = calculate_average(marks)
    students.append({
        "roll": roll, "name": name, "department": department,
        "semester": semester, "subjects": subjects, "marks": marks,
        "attendance": attendance
    })
    print(f"Record added. Average: {average:.2f}, Grade: {calculate_grade(average)}")

def find_student(roll):
    for student in students:
        if student["roll"] == roll:
            return student
    return None

def search_student():
    roll = read_non_empty("Enter roll number to search: ")
    student = find_student(roll)
    if student is None:
        print("Student record not found.")
        return
    display_student(student)

def display_student(student):
    average = calculate_average(student["marks"])
    print("-" * 45)
    print("Roll number :", student["roll"])
    print("Name        :", student["name"])
    print("Department  :", student["department"])
    print("Semester    :", student["semester"])
    print("Subjects    :", ", ".join(student["subjects"]))
    print("Marks       :", ", ".join(f"{m:g}" for m in student["marks"]))
    print("Attendance  :", f"{student['attendance']:.2f}%")
    print("Average     :", f"{average:.2f}")
    print("Grade       :", calculate_grade(average))

def display_all():
    if not students:
        print("No student records available.")
        return
    for student in students:
        display_student(student)

def show_averages():
    if not students:
        print("No student records available.")
        return
    for student in students:
        average = calculate_average(student["marks"])
        print(f"{student['roll']} - {student['name']}: "
              f"Average {average:.2f}, Grade {calculate_grade(average)}")

def menu():
    while True:
        print("\n===== STUDENT RECORD SYSTEM - UNIT 1 =====")
        print("1. Add student")
        print("2. Search student")
        print("3. Display all records")
        print("4. Calculate averages and grades")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            search_student()
        elif choice == "3":
            display_all()
        elif choice == "4":
            show_averages()
        elif choice == "0":
            print("Thank you. Program ended.")
            break
        else:
            print("Invalid choice. Select 0 to 4.")

if __name__ == "__main__":
    menu()
