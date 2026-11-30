'''1) 1. reate a student dictionary to store a student's details:
		Name: Rahul
		Age: 20
		Branch: Computer Engineering '''
'''
student={"name":"Rahul",
         "age":21,
        "Branch":"Computer engineering",
         }
# i) Display complete dictionary
print(student)

# ii) Display student's age
print("Student's age:", student["age"])'''

'''
2. Create a dictionary named products with the following data:
		'Laptop': 50000,
		'Mouse': 500,
		'Keyboard': 1000'''
'''
products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}

# i) Display price of Mouse
print("Mouse Price:", products["Mouse"])

# ii) Update keyboard price & display updated dictionary
products["Keyboard"] = 1200
print(products)'''

'''
3.Write a function calculate_grade() that accepts marks and returns:

	A for marks >= 90
	B for marks >= 75
	C for marks >= 50
	F for marks < 50'''
'''
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

marks = int(input("Enter your marks: "))
grade = calculate_grade(marks)

print("Your Grade is:", grade) '''

'''
4. Write a function reverse_number() that accepts an integer and returns the reversed number'''
'''
def reverse_number(num):
    rev = 0
    while num > 0:
        rem = num % 10
        rev = rev * 10 + rem
        num = num // 10
    return rev
num = int(input("Enter a number: "))
result = reverse_number(num)
print("Reverse Number:", result)'''
	
