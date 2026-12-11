class Parrot:
    species = "bird"
    def _init_(self, age, name):

        # runs by itself everytime a parrot is made
        # instance variables
        self.name = name
        if age < 0 :
            age = 0
            self.age = age

            # make two parrots
parrot_name = input("What is the name of the first parrot? ")
john = Parrot(parrot_name, 10)
woo = Parrot("woo", 15)

print(john.name, "is a", john.species)
print(woo.name, "is also a", Parrot.species)
print(john.name, "is", john.age, "years old")
print(woo.name, "is", woo.age, "years old")

ghost = Parrot("ghost", -3)
print(ghost.name, "is", ghost.age, "years old")

