class Student:
    bank_name = "ABC Bank"

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        #  print(self) this will print object itself with reference
        print(self.name)
        print(self.age)
        print(self.marks)

    @classmethod
    def change_bank_name(cls, bankName):
        cls.bank_name = bankName
        print(cls.bank_name)

    @staticmethod
    def add(a, b):
        return a + b


student = Student("Bilal", 20, 22)
student.display()

student.change_bank_name("MBC")

print(Student.add(5, 3))
