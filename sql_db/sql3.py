import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="VedikaShete@21",
        database="abc_40" #first create database abc_40 and then create table users in it
    )

    if connection.is_connected():
        cursor = connection.cursor()
        
        # Creating Database
        '''
        cursor.execute("CREATE DATABASE IF NOT EXISTS abc_40")
        print("Database created successfully!")
        '''
        # Creating Table
        '''
        create_table_query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(create_table_query)
        print("Table created successfully!")

        '''
        # Dropping Schema

        drop_schema="DROP SCHEMA IF EXISTS abc_40"
        cursor.execute(drop_schema)
        print("Schema Dropped Successfully")

        
except Error as e:
    print("Error while connecting to MySQL:", e)

finally:
    if "connection" in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")