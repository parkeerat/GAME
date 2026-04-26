import random
from diceagain import diceagain

def dicegame():
        print("Rules :")
        print("you will guess a number from 1-6")
        print("if that number matches mine you win")
        print("otherwise you lose")
        diceroll()

def diceroll():
    while True:
        check = input()
        if check.isdigit():
            if int(check) > 0 and int(check) <=6:
                userchoice = int(check)
                result(userchoice)
                break
           
            else:
                print("enter a valid number from 1-6")
                continue
        else:
            print("enter valid numbers")
            continue


def result(userchoice):
    gamechoice = random.randint(1,6)
    if userchoice == gamechoice :
        print("my number",gamechoice)
        print("CONGRATULATIONS !!!!!")
        print("YOU won")
        diceagain()

    else:
        print("my number",gamechoice)
        print("you lost")
        print("as expected")
        diceagain()
