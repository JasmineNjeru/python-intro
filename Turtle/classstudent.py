# a class keyword makes a blueprint called student
class Student:
    print("python read the student blueprint.")
    school = "sunrise school"

    # add a class variable
    grade = 10
    print("class variable grade: ", grade)

    # making two objects
    Anna = Student()
    Ryan = Student()
    print("Anna is a", type(Anna))

    # reading  shared class variables
    print("Anna's school: ", Anna.school, "| Ryan's grade: ", Ryan.grade)
    new_grade = int(input("new class grade? "))
    Student.grade = new_grade
    print("after changing the class grade: Anna", Anna.grade, "| Ryan", Ryan.grade)

    # giving one object its own value
    Anna.grade = 12
    print("Anna", Anna.grade, "| Ryan", Ryan.grade, "| Student", Student.grade)

