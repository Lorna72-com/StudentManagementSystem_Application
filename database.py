
import pyodbc


# SQL SERVER CONNECTION SETTINGS
DRIVER = "ODBC Driver 17 for SQL Server"
SERVER = "localhost"
DATABASE = "StudentDB"


def connect_db():
    try:
        # FIRST: Connect to SQL Server's master database
        master_connection = pyodbc.connect(
            f"DRIVER={{{DRIVER}}};"
            f"SERVER={SERVER};"
            "DATABASE=master;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;",
            timeout=10
        )

        master_connection.autocommit = True
        cursor = master_connection.cursor()

        # CREATE StudentDB IF IT DOES NOT EXIST
        cursor.execute("""
            IF DB_ID(N'StudentDB') IS NULL
            BEGIN
                CREATE DATABASE StudentDB;
            END
        """)

        cursor.close()
        master_connection.close()

        # SECOND: Connect to StudentDB
        connection = pyodbc.connect(
            f"DRIVER={{{DRIVER}}};"
            f"SERVER={SERVER};"
            f"DATABASE={DATABASE};"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;",
            timeout=10
        )

        cursor = connection.cursor()

        # CREATE STUDENT TABLE IF IT DOES NOT EXIST
        cursor.execute("""
            IF OBJECT_ID(N'dbo.StudentDetails', N'U') IS NULL
            BEGIN
                CREATE TABLE dbo.StudentDetails (
                    student_id INT IDENTITY(1,1) PRIMARY KEY,
                    university NVARCHAR(150),
                    school NVARCHAR(150),
                    county NVARCHAR(100),
                    first_name NVARCHAR(100),
                    second_name NVARCHAR(100),
                    surname NVARCHAR(100),
                    gender NVARCHAR(20),
                    course NVARCHAR(150),
                    regno NVARCHAR(50) NOT NULL UNIQUE,
                    year_of_study NVARCHAR(30)
                );
            END
        """)

        connection.commit()
        cursor.close()

        print("DATABASE CONNECTED SUCCESSFULLY!")
        print("DATABASE:", DATABASE)
        print("TABLE: StudentDetails")

        return connection

    except pyodbc.Error as error:
        print("DATABASE CONNECTION FAILED!")
        print("ERROR DETAILS:", error)
        return None
