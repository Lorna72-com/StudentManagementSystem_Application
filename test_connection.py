
import pyodbc

print("Available drivers:", pyodbc.drivers())

try:
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=localhost;'
        'DATABASE=master;'
        'Trusted_Connection=yes;',
        timeout=10
    )

    print("SUCCESS! SQL SERVER CONNECTION WORKS.")

    cursor = conn.cursor()
    cursor.execute("SELECT @@SERVERNAME, DB_NAME()")

    print("Server:", cursor.fetchone())

    conn.close()

except Exception as e:
    print("CONNECTION ERROR:", e)
