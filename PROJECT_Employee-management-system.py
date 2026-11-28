employees = []

def add_employee():
    employee_id = int(input("Enter the Employee's ID: "))
    name = input("Enter the name of the Employee: ")
    age = input("Enter the age of the Employee: ")
    designation = input("Enter the designation of the Employee: ")
    salary = int(input("Enter the Employee's salary: "))

                                     
    employee = {'ID': employee_id,'Name': name,'Age': age,'Designation': designation,'Salary': salary}
    employees.append(employee)
    print("Employee added successfully.")

# def search_employee():

def search_employee():
 name = input("Enter the name of the Employee to search: ")
for employee in employees:
    print("Employee Details found!!",employee)
    

        
#def update_employee():
 


# Main Menu
while True:
    print("$$$$$$$$  Employee Management System  $$$$$$$$")
    print("1. Add Employee Details")
    print("2. Search Employee Details")
    print("3. Calculate Salary")
    print("4. Delete Employee Details")
    print("5. Update Employee Details")
    print("6. View Employee Details")
    print("7. Exit")

    choice = int(input("Enter your choice (1-7): "))

    if int(choice) == 1:
        add_employee()

    elif int(choice) == 2:
        search_employee()

    elif int(choice) == 3:
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")
