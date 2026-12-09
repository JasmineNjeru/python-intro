# step one, create a list of classmates
classmates = ["John", "Ella", "Ethan", "Reginah", "Justin"]
print("Class list: ", classmates)

# step two, read the list without changing it
print("Total students: ", len(classmates))
print("First: ", classmates[0], "Last: ", classmates[-1])
print("First three: ", classmates[:3])

# step three, changing the list
def remove_students(names, name:)

if name in names:
    names.remove(name)
    return True
    return False

classmates.append("Maria")
leaver = input("Which student leaves the class?: ")
print("remove", leaver + ":", remove_student(classmates, leaver))
print("remove Ella(not in class)", remove_student(classmates, "Ella"))
classmates.sort()
print("sorted", classmates)

# step four, creating a dictonary (key and value)
teacher = {"name": "Miss Susan", "subject" : "python", "experience" : 4}
print("\nTeacher:" , teacher)

# read, update, add and remove keys
print("subject: ", teacher["subject"])
print("email: ", teacher.get("email", "not found"))
teacher["experience"] = 6
teacher["room"] = "Lab two"
teacher.pop("experience")
print("updated teacher: ", teacher)

# creating two lists
roll_number = [1, 2, 3, 4, 5]
directory = dict(zip(roll_number, classmates))
print("\nDirectory: ", directory)

def find_by_roll(book, roll)
    return book.get(roll, "no student with that roll number")

roll = int(input("roll number to look up? "))
print(f"Roll {roll}:", find_by_roll(directory, roll))
print("roll 9: ", find_by_roll(directory, 9))

empty_class = []

print("empty_class: ", len(empty_class), empty_class[:3], remove_student(empty_class, "Ella"))