# importing necessary libraries
from abc import ABC, abstractmethod
import inspect

# parent class  ABC let's python enforce abstract methods
def _init_(self, name, habitat):
    self.name = name
    self.habitat = habitat

    # every child inherits this method
    def display(self):
        print (f"Name: {self.name} | Habitat: {self.habitat}")

        # abstarct function
@abstractmethod
def speak(self):        # every child must write its own version

    pass

# worked example of a child class
class Dog(animal):

    def _init_(self, name, habitat, breed):
    animal._init_(self, name, habitat)
    self.breed = breed

    def speak(self):
        print(f"{self.name} ({self.breed}) says: woof! woof!")

        class Parrot(animal):

            def _init_(self, name, habitat, phrase):

                # call the parent constructor
                super()._init_(name, habitat)
if phrase == "":
    phrase = "hello"
    self.phrase = phrase

    # the Parrot repeats its phrase
    def speak(self):
        print(f"{self.name} says: {self.phrase}! {self.phrase}!")

class Lion(animal):
    def _init_(self, name, habitat, pride):

        # Lion's consructor
        super()._init_(name, habitat)
        self.pride = pride

        def speak(self):
                print(f"{self.name} (pride: {self.pride}) says: ROARRR!")

                # one loop works for every child class
                def run_show(animals):
                    if len(animals) == 0:
                        print("No animals in the show yet.")

                        for animal in animals:
                            animal.display()
                            animal.speak()

                            dog_name = input("Name of the dog? ")
                            show = [Dog(dog_name, "Home", "Labrador"), Parrot("Polly", "Jungle", "Pretty bird"), Parrot("kiwi", "Jungle", ""), 
                                    Lion("Simba", "Savanah", "Pride rock")]
                            print("=== Animal Sound Show ===")
                            run_show(show)
                            run_show([])
                            print("Is Animal Abstract? ", inspect.isabstract(animal))
                            print("Bruno is an aminal: ", isinstance(show[0], animal), "| a Parrot: ", isinstance(show[0], Parrot))
print("Look up order for Lion: ",[c._name_ for c in Lion._ mro_])


