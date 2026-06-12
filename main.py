# Student Management System

class Student:
    def __init__(self, roll_no, name, course):
        self.roll_no = roll_no
        self.name = name
        self.course = course

    def display(self):
        print("\nStudent Details")
        print("Roll No :", self.roll_no)
        print("Name    :", self.name)
        print("Course  :", self.course)


students = []

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        course = input("Enter Course: ")

        student = Student(roll_no, name, course)
        students.append(student)

        print("Student Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No Students Found!")
        else:
            print("\n--- Student List ---")
            for student in students:
                student.display()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")