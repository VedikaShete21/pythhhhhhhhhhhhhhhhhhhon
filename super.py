class company:#use of super key
    def get_company_name(self):
        print("In parent company")
        return 'tcs'

class employee(company): #create attribute of parent class in child class
    def info(self):
        c_name=super().get_company_name()
        print("Aryan works in",c_name)

#get the company name using super key

emp=employee()
emp.info()