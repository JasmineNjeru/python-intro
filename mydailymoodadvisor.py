# user input

name = input("Enter my name is: ")
mood = input(" What is my mood today: ")
energy_level =float(input("My energy level today is: "))

# if statement

if  energy_level > 40:
        print("Take a short nap")

    # if else

        if energy_level > 29:
         print("Bake a cake")

        else:
                 print("watch a movie")

        # elif statement

        if energy_level > 35:
                print("Go for a walk")

        elif energy_level > 40:
                 print("Attend a dance class")

        elif energy_level > 45:
                print("Do laundry")

        else:
            print("Read a book")

            # date and time module
        import datetime
        import calendar

        current_time = datetime.datetime.now()
        print("current_time", current_time)

        print(calendar.calendar(current_time.year))

