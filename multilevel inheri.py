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