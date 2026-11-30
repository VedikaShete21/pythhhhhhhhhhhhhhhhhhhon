student_dict = {
    "roll_number": 101,
    "name": "Aryan",
    "std": 9,
    "marks": 85
}

#print(student_dict)
# Accessing values using keys
#roll_number = student_dict["roll_number"]
#print("Roll Number:", roll_number)
'''
roll_number_get = student_dict.get("roll_number")#using get() method to access value
print("Roll Number using get():", roll_number_get)'''

student_dict["College"] = "Saraswati" #adding new key-value pair
print("After adding College:", student_dict)

#getting all keys 
#i=student_dict.keys()
#print("Keys:", i);

#getting all values
'''
j=student_dict.values()
print("Values:", j);'''

#for student_key in student_dict.keys(): #getting all keys using for loop
   # print(student_key)
'''
for student_value in student_dict.values(): #getting all values using for loop
    print(student_value)'''




