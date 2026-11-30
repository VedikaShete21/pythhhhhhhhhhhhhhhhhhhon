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
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age

p1 = person("John", 36)
p2_age = p1.getAge()

print("Age:", p2_age)