# types of data

snack = "chocolate"
price = 20.5
quantity = 5
availability = True

print("snack name", snack)
print("price", price)
print("quantity in  stock", quantity)
print("is it available?", availability)

print(type(snack))
print(type(price))
print(type(quantity))
print(type(availability))

# arthimetric operations

total = price * quantity
print("total value: $", total)
print("sale price: $", price - 5)
print("double stock", quantity * 3)

# comparison operators

print("is price under 10$?", price < 10)
print("is quantity more than 5?", quantity > 5)
print("is price exactly 20$?", price == 20.5)

# string operations

Jasmine_store = " Fast" + " " + "Foods"
print("shop name", Jasmine_store)
print("letters in snack", len(snack))
print("first letter", snack[0])

# swaping values

snack_a = 12
snack_b = 1.30
print("before", snack_a, "and", snack_b)

temp = snack_a
snack_a = snack_b
snack_b = temp

print("after", snack_a, "and", snack_b)