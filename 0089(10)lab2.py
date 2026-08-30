employees = [
    ("E101", "Ali", "IT", 85000),
    ("E102", "Sara", "HR", 75000),
    ("E103", "Ahmed", "IT", 95000),
    ("E104", "Zain", "Finance", 90000)
]

emp_dict = {emp[0]: {"name": emp[1], "department": emp[2], "salary": emp[3]} for emp in employees}

it_employees = [details["name"] for details in emp_dict.values() if details["department"] == "IT"]

avg_salary = sum(details["salary"] for details in emp_dict.values()) / len(emp_dict)

highest_earner = max(emp_dict.values(), key=lambda x: x["salary"])["name"]

departments = {details["department"] for details in emp_dict.values()}

dept_counts = {}
for details in emp_dict.values():
    dept = details["department"]
    dept_counts[dept] = dept_counts.get(dept, 0) + 1

search_id = "E103"
retrieved_employee = emp_dict.get(search_id)

print("IT Employees:", it_employees)
print(f"Average Salary: {avg_salary:.2f}")
print("Highest Earner:", highest_earner)
print("Unique Departments:", departments)
print("Department Counts:", dept_counts)
print(f"Lookup for {search_id}:", retrieved_employee)