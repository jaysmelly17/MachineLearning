living_situation = input("do you have a yard (yes/no?): ")
yard_size = input("is yard large (yes/no?): ")
active_lifestyle = input("do you have an active lifestyle (yes/no?): ")

if living_situation == "yes":
    if yard_size == "yes":
        if active_lifestyle == "yes":
            print("You should get a dog!")
        else:
            print("You should get a cat!")
    else:
        if active_lifestyle == "yes":
            print("You should get a bird!")
        else:
            print("You should get a fish!")



