from sp import spgame
from dice import dicegame


def gamemenu():
    while True:
        print("WELCOME")
        print("Choose Game")
        print(" 1. stone paper scissors \n 2. dice roll game \n 3. exit")

        gamechoice = input()

        if gamechoice == "1":
            spgame()

        elif gamechoice == "2":
            dicegame()

        elif gamechoice == "3":
            print("Thank you for Playing")
            break
         
        else :
            print("please choose from 1-3")
