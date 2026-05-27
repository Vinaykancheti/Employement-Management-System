from Operations import (
    add_employee,
    view_employees


)

while True :
        print("\n==========Employee managemnt System===========")
        print("1.Add Employee")
        print("2.ViewEmployees")
        print("3.Exit")
        choice = input("Enter Choice: ")

        if choice == "1":
            name = input ("Enter Name:")
            dept = input("Enter Department:")
            sal = input("Enter Salary:")
            add_employee (name,dept,sal)
            
        elif choice == "2" :
            view_employees()
            
        elif choice == "3" :
            print("Exiting Application")
            break

        else :
            print("Invalid Choice")