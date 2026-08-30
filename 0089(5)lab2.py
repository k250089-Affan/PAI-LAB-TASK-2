employees = {
    101: {
        "name": "Sohaib",
        "department": "IT",
        "salary": 45000,
        "job": "Programmer"
    },

    102: {
        "name": "Rafay",
        "department": "HR",
        "salary": 61000,
        "job": "Manager"
    }
}

employee_id = int(input("Enter employee ID to search: "))

if employee_id in employees:
    print(employees[employee_id])
else:
    print("Employee not found")

employee_id = int(input("\nEnter new employee ID: "))
name = input("Enter name: ")
department = input("Enter department: ")
salary = float(input("Enter salary: "))
job = input("Enter job title: ")

employees[employee_id] = {
    "name": name,
    "department": department,
    "salary": salary,
    "job": job
}

print("Employee added successfully.")

employee_id = int(input("\nEnter employee ID to update salary: "))

if employee_id in employees:
    new_salary = float(input("Enter new salary: "))
    employees[employee_id]["salary"] = new_salary
    print("Salary updated.")
else:
    print("Employee not found")

employee_id = int(input("\nEnter employee ID to remove: "))

if employee_id in employees:
    del employees[employee_id]
    print("Employee removed.")
else:
    print("Employee not found")