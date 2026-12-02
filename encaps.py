
'''
class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print()


class StudentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_student(self, roll_no, name, marks):
        student = Student(roll_no, name, marks)
        self.studentlist.append(student)
        print("Student added successfully!")

    def display_students(self):
        if not self.studentlist:
            print("No student record found")
            return

        for student in self.studentlist:
            student.display()

    def find_student(self, roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                return student

        return None

    def delete_student(self, roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                self.studentlist.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")


def main():
    system = StudentManagementSystem()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Find Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            roll_no = int(input("Enter roll number: "))
            name = input("Enter student name: ")
            marks = int(input("Enter marks: "))

            system.add_student(roll_no, name, marks)

        elif choice == 2:
            roll_no = int(input("Enter roll number to find: "))

            student = system.find_student(roll_no)

            if student:
                student.display()
            else:
                print("Student not found!")

        elif choice == 3:
            roll_no = int(input("Enter roll number to delete: "))

            system.delete_student(roll_no)

        elif choice == 4:
            system.display_students()

        elif choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
    '''

# Employee Management System
class Employee:
    def __init__(self, emp_id, name, salary, dept):
        self.id = emp_id
        self.name = name
        self.salary = salary
        self.dept = dept

    def display(self):
        print("ID:", self.id)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.dept)
        print()

#Management functions
class EmployeeManagementSystem:
    def __init__(self):
        self.employeelist = []

    def add_employee(self, emp_id, name, salary, dept):
        employee = Employee(emp_id, name, salary, dept)
        self.employeelist.append(employee)
        print("Employee added successfully")

    def display_employees(self):
        if not self.employeelist:
            print("No employee record found")
            return
        for employee in self.employeelist:
            employee.display()

    def find_employee(self, emp_id):
        for employee in self.employeelist:
            if employee.id == emp_id:
                return employee
        return None

    def delete_employee(self, emp_id):
        employee = self.find_employee(emp_id)
        if employee:
            self.employeelist.remove(employee)
            print("Employee deleted successfully ")
        else:
            print("Employee not found ")

# Main function to run the Employee Management System

def main():
    system = EmployeeManagementSystem()
    while True:
        print("\n--Employee Management System--")
        print("1. Add Employee")
        print("2. Find Employee")
        print("3. Delete Employee")
        print("4. Display All Employees")
        print("5. Exit")
#adding choice input validation to avoid ValueError when user enters non-integer input
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number!")
            continue
#append
        if choice == 1:
            emp_id = input("Enter employee ID: ")
            name = input("Enter employee name: ")
            try:
                salary = int(input("Enter salary: "))
            except ValueError:
                print("Invalid salary! Please enter a numeric value.")
               
            dept = input("Enter department: ")
            system.add_employee(emp_id, name, salary, dept)
#find
        elif choice == 2:
            emp_id = input("Enter employee ID to find: ")
            employee = system.find_employee(emp_id)
            if employee:
                employee.display()
            else:
                print("Employee not found ")
#delete
        elif choice == 3:
            emp_id = input("Enter employee ID to delete: ")
            system.delete_employee(emp_id)
#display
        elif choice == 4:
            system.display_employees()
#exit
        elif choice == 5:
            print("Exited the program")
            break
#validation for invalid choice
        else:
            print("Invalid choice!")

#call main function
if __name__=="__main__":
    main()