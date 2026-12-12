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
