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