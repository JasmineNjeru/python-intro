
def factorial(jazz):
    if jazz == 1:
        return jazz
    else:
        return jazz * factorial(jazz - 1)

money = int(input("Enter a value: "))

if money < 0:
    print("Sorry, the product does not exist")

elif money == 0:
        print("The factorial of 0 is 1")

else:
        print("The factorial of", money, "is", factorial(money))
