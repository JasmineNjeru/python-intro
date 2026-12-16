# accept input from user

number = int(input("Enter a number:"))
# check if number is greater than 1

if number > 1:
    #loop only to raise it to the power of the digit for efficiency

    for i in range(2, int(number ** 5)+ 1):
        