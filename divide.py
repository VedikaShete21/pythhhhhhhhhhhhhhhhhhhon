'''
try:
    num = int(input("Enter a number: "))
    result = 100/num
    print("The result is:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.") # if user enters 0

except ValueError:
    print("Error:Please enter a numeric value.") # if value is not numeric

except NameError:
    print("Error: NameError occurred.") # for variable is not declared

finally:
    print("Thank you for using the program.");'''

#for loop eg 

#for i in range(5):
    #print("Hello");
    #print(i);
'''
for i in range(10,21):
    print( i);'''
'''
sum=0
for i in range(1,11):
    sum=sum+i;
print("The sum of first 10 natural numbers is:",sum);
'''
'''
for i in range(1,11):
    if i%2==0:
        print(i,"is even");
    else:
        print(i,"is odd");'''

#for i in range(10, 21, 2):
    #print(i);
'''
for i in range(11, 20, 2):
    print(i);'''

#students = ["Aryan", "Sidd", "Pawar", "Vedika"]
#print(students);
#print(students[2])

#for student in students:
 #   print(student)

#employees list 
'''
employees = ["Aryan", "Sidd", "Pawar", "Vedika"]
employees.append("Rujul")
employees.remove("Pawar")
del employees[1]
for employee in employees:  
    print(employee)'''

student_list = ["Aryan", "Vedika", "Rujul"]

print(student_list)

print("Before adding Pawar")
print(student_list)

print("After adding Pawar")
student_list.append("Pawar")
print(student_list)

print("Removed Rujul")
student_list.remove("Rujul")
print(student_list)

print("Removed Aryan")
del student_list[0]
print(student_list)

print("Final Student List")

for student in student_list:
    print(student)