class animal: #parent class
    def __init__(self, name, legs):
        self.name = name
        self.legs = legs


class Dog(animal): #child class
    def display(self):
        print("Animal Name:", self.name)
        print("Number of Legs:", self.legs)
a1 = Dog("Dog", 4)
a1.display()