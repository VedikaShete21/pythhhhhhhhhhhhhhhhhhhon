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
        insert_query = "INSERT INTO employees (EmployeeID,FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES (10,'vedika', 'shete','vedikashete@21',50000,'F',2)"
        cursor.execute(insert_query)
        connection.commit()
except Error as e:
    print("Error while connecting to MySQL", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")