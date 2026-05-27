from DBCall import get_connection # type: ignore

#add employees 

def add_employee (name,department,salary):
    conn= get_connection()
    cursor = conn.cursor()

    query ="""
        insert into Employeespy (name,department,salary)
        values (?,?,?)

    """
    cursor.execute(query,(name,department,salary))

    conn.commit()

    print("Employee Added Successfully")

    conn.close()


def view_employees():
    conn = get_connection()
    cursor = conn.cursor()
    query = """select * from Employeespy"""
    cursor.execute(query)
    rows = cursor.fetchall()
    print("\nEmployees List\n")
    for row in rows:
        # print(f"ID:{row.id}")
        print(f"Name:{row.name}")
        print(f"Department:{row.department}")
        print(f"Salary:{row.salary}")
        print("===================================")

    conn.close()