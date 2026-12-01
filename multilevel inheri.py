'''
class vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside car class")

class Sportscar(car):
    def sportscar_info(self):
        print("Inside sportscar class")

s_car = Sportscar()
s_car.vehicle_info()
s_car.car_info()
s_car.sportscar_info()
'''
'''
class family:
    def family_info(self):
        print("Inside family class")

class father(family):
    def father_info(self):
        print("love u daughter! ")

class daughter(father):
    def daughter_info(self):
        print("love u daddy! ")                

d = daughter()
d.family_info()
d.father_info()
d.daughter_info()
'''

# Parent class 1
class person:
    def person_info(self, name, age):
        print('inside Person class')
        print('Name:', name)
        print('Age:', age)

# Parent class 2
class Company:
    def company_info(self, company_name, location):
        print('inside Company class')
        print('Company Name:', company_name, 'Location:', location)

# Child class
class employee(person, Company):
    def employee_info(self, salary, skill):
        print('inside Employee class')
        print('Salary:', salary, 'Skill:', skill)

# Create object of employee
emp = employee()

# Calling methods
emp.person_info('Vedika', 25)
emp.company_info('TCS', 'Pune')
emp.employee_info(50000, 'Python')
