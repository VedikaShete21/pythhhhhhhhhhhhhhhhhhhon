import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "VedikaShete@21",
        database = "employeedb"    )

    if connection.is_connected():
        cursor = connection.cursor()
        '''insert_query = "INSERT INTO employees (EmployeeID,FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES (10,'vedika', 'shete','vedikashete@21',50000,'F',2)"
        cursor.execute(insert_query)
        connection.commit()'''

        '''insert_query= "INSERT INTO departments (DepartmentID,DepartmentName,Location) VALUES (%s,%s,%s)"
        values=("7","DS","Pune")
        cursor.execute(insert_query, values)
        connection.commit()'''

        '''insert_query= "INSERT INTO departments (DepartmentID,DepartmentName,Location) VALUES (%s,%s,%s)"
    values=[("8","AI","badlapur"),("9","ML","thane"),("10","DL","inderii")]
    cursor.executemany(insert_query, values)
    connection.commit()'''
    #### update row ######

    '''query = "UPDATE employees SET lastname = 'Saidev' where FirstName = 'Rahul'"
    cursor.execute(query)
    connection.commit()'''
    ##### delete row ####

    '''parent_query = "DELETE FROM employee_project WHERE EmployeeID =1"
    cursor.execute(parent_query)
    connection.commit()'''
    
    '''delete_query = "DELETE FROM employees WHERE FirstName = 'Rahul'"
    cursor.execute(delete_query)
    connection.commit()'''

    ##### fetch all rows ####

    '''cursor.execute("SELECT * FROM departments")
    myresult = cursor.fetchall()
    for data in myresult:
     print(data)'''

    '''query = "SELECT * FROM departments where location = 'Delhi'"
    cursor.execute(query)
    myresult = cursor.fetchall()
    for data in myresult:
        print(data)'''

    #order by 
    '''query = "SELECT * FROM employees order by FirstName"
    cursor.execute(query)
    myresult = cursor.fetchall()
    for data in myresult:
        print(data)'''
    ### joinss####

    '''select_query = "SELECT employees.FirstName, employees.LastName, departments.DepartmentName FROM employees INNER JOIN departments ON employees.DepartmentID = departments.DepartmentID"
    cursor.execute(select_query)
    myresult = cursor.fetchall()
    for data in myresult:
        print(data)'''

    

    

    

    
    

except Error as e:
    print("Error while connecting to MySQL", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")


     