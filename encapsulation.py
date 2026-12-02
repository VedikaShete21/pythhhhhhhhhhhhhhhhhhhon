class Student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def display_info(self):
        print("Name:", self.name)
        print("Roll Number:", self.rollno)
        print("Marks:", self.marks)
        print("-------------------------")


class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_student(self, rollno, name, marks):
        student = Student(name, rollno, marks)
        self.studentsList.append(student)
        return True

    def display_students(self):
        for student in self.studentsList:
            student.display_info()


def main():
    system = StudentManagementSystem()
    system.add_student(1, "Aryan", 34)
    system.add_student(2, "Rohan", 45)
    system.display_students()


if __name__ == "__main__":
    main()