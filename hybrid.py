'''
class vehicle:  #parent class
    def vehicle_info(self):
        print("This is a vehicle.")

class car(vehicle): #child class
    def car_info(self):
        print("This is a car.")

class Trunck(vehicle): #child class
    def truck_info(self):
        print("This is a truck.")

#sports car can inherit from car class and vehicle class
class SportsCar(car, vehicle):
    def sports_car_info(self):
        print("This is a sports car.")

#create object of SportsCar
s_car = SportsCar()

s_car.vehicle_info()  # Inherited from vehicle class
s_car.car_info()      # Inherited from car class
s_car.sports_car_info() # Inherited from sports car class
'''
#hirerchical inheritance
class Vehicle:
    def vehicle_info(self):
        print("This is a vehicle.")

# Hierarchical inheritance
class Car(Vehicle):
    def car_info(self, name):
        print("This is a car:", name)

class Truck(Vehicle):
    def truck_info(self, name):
        print("This is a truck:", name)

# Multiple inheritance
class SportsVehicle(Car, Truck):
    def sports_info(self):
        print("This is a sports vehicle.")

# Object of SportsVehicle
s1 = SportsVehicle()

s1.vehicle_info()
s1.car_info("BMW")
s1.truck_info("Ford")
s1.sports_info()

