class Employee:

    dep = ["IT", "Operation", "HR", "Admin"]

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def info(self, city="Delhi"):
        print(f"Employee {self.name} living in {city}.")

    @classmethod
    def get_department(cls):
        print(f"Department of class: {cls.dep}")

    @staticmethod
    def greet():
        print("Welcome to our Company")


Emp1 = Employee("Sam", 200000)

Emp1.info()
Emp1.info("Mumbai")
Employee.get_department()
Employee.greet()
