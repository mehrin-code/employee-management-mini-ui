from employee import employee
employee1=employee(101,"john","john@example.com")
employee2=employee(102,"peter","peter@example.com")
employee3=employee(103,"rose","rose@example.com")
print(employee1.display_details())
print(employee2.display_details())
print(employee3.display_details())

from developer import developer
developer=developer(201,"peter","peter@example.com","python")
print(developer.display_details())

from manager import manager
manager=manager(301,"Tom","Tom@example.com",5)
print(manager.display_details())