class shape:  #parent class
    def calc_area():
        pass
    def calc_perimeter():
        pass

class Circle(shape):  #child class
    def __init__(self, radius):
        self.radius = radius

    def calc_area(self):
        return 3.14 * self.radius * self.radius

    def calc_perimeter(self):
        return 2 * 3.14 * self.radius    

print("Area of Circle:", Circle(5).calc_area())
print("Perimeter of Circle:", Circle(5).calc_perimeter())