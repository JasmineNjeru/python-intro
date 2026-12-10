# creating two recipe cards as tuples(they never change)
soup = ("carrots", "pumpkin", "beetroot", "brocoli")
food = ("rice", "pilau", "cabbage", "chapati")
all_recipes = (soup, food)
print("soup one: ", soup)

# read the tuples without changing them
print("name: ", soup[0], "| level: ", soup[-1])
print("food time: ", all_recipes[1][2])
print("cuisine and minute: ", soup[1:3])

# loop over a tuple
print("soup card: ")
for detail in soup:
    print("-", detail)

    # ingredients list as typed by cook Jasmine
soup_list = ["pumpkin", "carrots", "greens", "vegetables", "brocoli", "beetroot", "carrots", "greens"]
food_items = {"rice", "vegetables", "stew", "ugali", "cabbage", "greens"}
soup_items = set(soup_list)
print("soup items: ", len(soup_items), sorted(soup_items))

# change the sets

extra = input("add one ingredient to the soup: ")
soup_items.add(extra)
soup_items.discard("brocoli")
soup_items.discard("basil")
print("updated soup items: ", sorted(soup_items))


# compare the two sets
every_item = soup_items.union(food_items)
shared = soup_items.intersection(food_items)
only_soup = soup_items.difference(food_items)
not_shared = soup_items.symmetric_difference(food_items)

print("every item: ", sorted(every_item))
print("shared: ", sorted(shared))
print("only soup: ", sorted(only_soup))
print("not shared: ", sorted(not_shared))


# edge cases
print("Is garlic in food", "garlic", in food_items)
print("empty braces make a: ", type({}).__name__, "| set() makes a: ", type(set()).__name__)
print("shared with an empty set: ", food_items.intersection(set()))