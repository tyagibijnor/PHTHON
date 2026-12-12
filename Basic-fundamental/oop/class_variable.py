
class Student:

    department = ["IT", "Operations", "Support"]

    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def study(self, study_hours):
        print(f"{self.name} study {study_hours} hours daily.")


if __name__ == "__main__":

    s1 = Student("Tom", 20, 2000)

    help(s1)
    help(Student)

    print(s1.__dict__)
    print(s1.department)

    s1.study(4)
