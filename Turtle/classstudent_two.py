class Student:
    school = "sunrise school"
    def introduction(self):                     # a method is a function inside a class
return "hi i am at " + self.school

def details(self):
    return f"My name is {self.name} and i study in grade {self.grade}. "

    # creating an object
    Anna = Student()
    Anna.name = input("Student name? ")
    Anna.grade = int(input("grade? "))

    print(Anna.introduction())
    print(Anna.details())
    print(Student.details(Anna))

    # same method another object
Ryan = Student()
Ryan.name = "Ryan"
Ryan.grade = 9
print(Ryan.details())