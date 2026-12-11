class Parrot:
    species = "bird"
def _init_(self, name, age):
    self.name = name
    if age < 0 :
age = 0
self.age = age

# method with a parameter
def sing(self, song):
    if song == "":
        return f"{self.name} sings {song}"
    
# method with no extra parameter
def dance(self):
    return f"{self.name} is now dancing"

# method that changes the object
def birthday(self):
    self.age = self.age + 1
    return self.age

Parrot_name = input("name of first Parrot? ")

james = Parrot(Parrot_name, 10)
woo = Parrot("Woo", 15)
song = input("which song does the parrot sing? ")
print(james.sing(song))
print(james.sing(""))
print(james.dance())
print("after the birthday", james.name, "is", james.birthday())
print(woo.name, "is still", woo.age)