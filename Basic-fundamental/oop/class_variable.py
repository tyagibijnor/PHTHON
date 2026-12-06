class Student:

    department = ["IT", "Operations", "Support"]

    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def study(self, study_hours):
        print(f"{self.name} study {study_hours} hours daily.")


S1 = Student("Tom", 20, 2000)

help(S1)
help(Student)

print(S1.__dict__)
{"name": "Tom", "age": 20, "salary": 2000}

print(S1.department)
["IT", "Operations", "Support"]

S1.study(4)
