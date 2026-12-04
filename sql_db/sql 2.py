
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="VedikaShete@21",
        database="university_db"
    )

    if connection.is_connected():
        print("MySQL connected successfully")

        cursor = connection.cursor()

        '''insert_query = "INSERT INTO students (student_id, student_name, gender, city, dept_id, admission_year) VALUES (8, 'John Doe', 'Male', 'New York', 1, 2020)"
        cursor.execute(insert_query)
        connection.commit()'''

        '''insert_query= "INSERT INTO courses (course_id,course_name,credits) VALUES (%s,%s,%s)"
        values=("8","DataAnalytics","4")
        cursor.execute(insert_query, values)
        connection.commit()'''

        ### update row ######

        '''query = "UPDATE students SET city = 'Badlapur' WHERE student_name = 'Amit Pawar'"
        cursor.execute(query)
        connection.commit()'''

### delete row ######

        '''parent_query = "DELETE FROM student_courses WHERE student_id = 1"
        cursor.execute(parent_query)
        connection.commit()'''

        '''delete_query = "DELETE FROM students WHERE student_name = 'Amit Pawar'"
        cursor.execute(delete_query)
        connection.commit()'''

        ##### fetch all rows ####

        '''cursor.execute("SELECT * FROM courses")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''

        '''query = "SELECT * FROM courses WHERE credits = 4"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''

        # order by 
        '''query = "SELECT * FROM students ORDER BY student_name"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''
        



except Error as e:
    print("Error while connecting to MySQL", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        if 'cursor' in locals():
            cursor.close()

        connection.close()
        print("MySQL connection is closed")


