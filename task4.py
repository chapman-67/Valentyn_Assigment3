import json

employees = [
      {"name": "Олена", "department": "Marketing", "salary": 25000},
      {"name": "Ігор", "department": "IT", "salary": 55000},
      {"name": "Наталія", "department": "Marketing", "salary": 28000},
      {"name": "Олег", "department": "HR", "salary": 22000},
      {"name": "Андрій", "department": "IT", "salary": 48000},
      {"name": "Марія", "department": "IT", "salary": 52000},
]
def get_department_stats(employee_list, target_dept):
    dept_employees = []
    for employee in employee_list:
        if employee["department"] == target_dept:
            dept_employees.append(employee)

    total_salary = 0
    top_earner = dept_employees[0]
    for employee in dept_employees:
        total_salary += employee["salary"]
        if employee["salary"] > top_earner["salary"]:
            top_earner = employee
    average_salary = total_salary / len(dept_employees)
    return {
        "department": target_dept,
        "average_salary": round(average_salary, 2),
        "top_earner": top_earner["name"],
        "count": len(dept_employees)
    }

it_stats = get_department_stats(employees, "IT")
marketing_stats = get_department_stats(employees, "Marketing")

print(json.dumps(it_stats, ensure_ascii=False, indent=4))
print(json.dumps(marketing_stats, ensure_ascii=False, indent=4))

#Творче доповнення

total_payroll = 0
for employee in employees:
    total_payroll += employee["salary"]
print("Загальний фонд зарплат компанії:", total_payroll, "грн")