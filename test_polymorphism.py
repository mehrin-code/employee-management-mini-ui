from employee import employee
from developer import developer
from manager import manager

employees=[
    employee(101,"john","john@example.com"),
    developer(201,"peter","peter@example.com","python"),
    manager(301,"Tom","Tom@example.come",5)
]
for employee in employees:
    print(employee.display_details())