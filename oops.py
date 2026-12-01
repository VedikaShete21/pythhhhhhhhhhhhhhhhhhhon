'''
class person:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
p1 = person("John", 36)
p_name = p1.name
print("Name:", p_name) 
 # Output: John
p_age = p1.age
print("Age:", p_age)
'''
'''
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age

p1 = person("John", 36)
p2_age = p1.getAge()

print("Age:", p2_age)
'''
'''
class circle:
    pi = 3.14

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return self.pi * (self.radius ** 2)

r = float(input("Enter radius: "))

c1 = circle(r)

print("Area:", c1.area())
'''

class course_info:
    college_name = "Saraswati college"

    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration
       # self.college_name = college_name

    def show_info(self):
        print("Course Name:", self.course_name)
        print("Duration:", self.duration)
        print("College Name:", self.college_name)
      

vedika = course_info("B.Tech", "4 years")
vedika.show_info()