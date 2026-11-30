#decorator example
def changecase(func):
   def myinner():
      return func().upper()
   return myinner

#syntax for decorator call greet function with decorator

@changecase
def myfunction():
    return "Hello, Aryan!"

@changecase
def otherfunct():
   return "Nice to meet you!"

print(myfunction())
print(otherfunct())

