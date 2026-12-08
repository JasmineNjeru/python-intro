# accept input from the user

number = int(input("Enter a number: "))

# check if number is greater than 1

if number > 1:
    # loop only to the square root of number for efficiency
    for i in range(2, int(number ** 0.5) + 1):

# if number is divisible by any number, its not a prime
        if number % i == 0:
            print(f"{number} is not a prime number")
        break
else:
    print(f"{number} is a prime number")
else:
        
print(f"{number} is not a prime number")