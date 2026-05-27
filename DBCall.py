import pyodbc  # type: ignore

def get_connection():
    try:
        conn = pyodbc.connect(
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=localhost\\SQLEXPRESS;'
            'DATABASE=Practice;'
            'Trusted_Connection=yes;'
        )

        # print("Database Connected Successfully")
        return conn

    except Exception as e:
        print("Connection Failed")
        print(e)


# Calling function
connection = get_connection()
