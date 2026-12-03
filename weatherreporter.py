# user input

city = input("Enter your city name: ")
temp = float(input("What is the temperature today in C: "))

# if statement

if temp > 35:
    print("It is very hot outside!")

    # if else

    if temp > 30:
        print("let's go swimming")
    else:
        print("stay indoors!")

        # elif statement

        if temp < 31:
            print("Let's go on a picnic")

        elif temp < 28:
            print("Let's go cycling")

        elif temp < 20:
           print("Wear a jacket")

        else:
            print("Take a nap")

    # date and time module
    import datetime 
    import calendar

    current_time = datetime.datetime.now()
    print("City:", city)
    print("Current time:", current_time)

    print(calendar.calendar(current_time.year))
