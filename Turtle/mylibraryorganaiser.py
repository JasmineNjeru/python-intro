shelf = ("mathematics", "science", "english", "agriculture")
code = [33, 33.4, 335, 35]
print(list(zip(shelf, code)))

library = dict(zip(shelf, code))
print(library)

# librarian's card
librarian = {"name":"Steve","gender": "male","library":"City Hall  Library", "section": "Books and Novels(s12)"}
print("librarian: ")

print(librarian["name"])
print(librarian["library"])
print(librarian["gender"])
print(librarian["section"])