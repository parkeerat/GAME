def diceagain():
    while True: 
        from dice import dicegame
        print("do you wish to again")
        dice = input("yes or no").lower()

        if dice == "yes" :
            print("may luck be with you")
            dicegame()
            return

        elif dice == "no" :
            print("thank you for playing")
            return

        else :
            print("answer only with yes or a no")
