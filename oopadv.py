class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(self.name)
        print(self.age)


class Student(Person):
    def __init__(self, name, age, university):
        super().__init__(name, age)
        self.university = university

    def study(self):
        print(f"{self.name} is studying at {self.university}")

    def introduce(self):
        super().introduce()
        print(f"I am studying at {self.university}")


student = Student("Bilal", 22, "COMSATS")
student.introduce()
# student.study()
