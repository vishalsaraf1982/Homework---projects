print("====== WELCOME TO RIDE BUILDER ======")
print("Step 1 : choose your vehicle :")

choice=int(input("Enter 1 for Bike and 2 for car "))
print()

if choice == 1 :
    print("Step 2 : Pick your bike :type 1 for scooter; 2 for mountainbike ")
    print()
    bike_type  =int(input(1 or 2 ))

    if bike_type == 1:
        print("You picked a scooter ")
        print("Top speed: (80km/h )")
        print("Best for city roads ")
    elif bike_type==2 :
        print("You picked a mountain bike ")
        print("Top speed: 40 km/h ")
        print("Best for offroad rides ")
    else :
        print("Invalid choice ")
elif choice == 2 :
    print("Step 2 choose your car type ")
    print()
    car_type =int(input("1 for sedan 2 for SUV "))
    if car_type == 1 :
        print("You have chosen a sedan")
        print ("5 Seats ")
        print("Best for family trips ")
    elif car_type == 2 :
        print("You have chosen an SUV")
        print ("Best for offroad adventures ")
        print("7 Seats ")
    else:
        print("Invalid choice ")
else:
    print("That was not a valid choice ")
    print("Please enter 1 for bike or two for car ")

print ("=== Your custom ride is ready=== ")
print ("Enjoy the journey ")