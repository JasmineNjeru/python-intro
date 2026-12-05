# this is a simple calculator

# this function adds two numbers
def addition(first_number, second_number):
    return first_number + second_number

# this function subtracts two numbers
def subtraction(first_number, second_number):
    return first_number - second_number

# this function multiplies two numbers
def multiplication(first_number, second_number):
    return first_number * second_number

# this function divides two numbers
def division(first_number, second_number):
    return first_number / second_number

first_number = int(input("\nEnter first number: "))
second_number = int(input("Enter second number: "))

print("sum: ", addition(first_number, second_number))
print("difference: ", subtraction(first_number, second_number))
print("product: ", multiplication(first_number, second_number))
print(f"quotient: , {division(first_number, second_number)} \n")