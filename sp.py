import random
from spagain import spagain

def spgame():
    options = ["stone","paper","scissor"]
    print("stone,paper or scissor")
    userchoice = input().lower()

    gamechoice = random.choice(options)

    if userchoice ==  gamechoice :
        print("its a draw")
        print("we chose same")

    elif (userchoice == "stone" and gamechoice == "paper") or\
        (userchoice == "scissor" and gamechoice == "stone") or \
        (userchoice == "paper" and gamechoice == "scissor") :
        print("you lose")
        print("i chose",gamechoice)
        print("you cose",userchoice)


    elif (userchoice == "stone" and gamechoice == "scissor") or\
        (userchoice == "paper" and gamechoice == "stone") or\
        (userchoice == "scissor" and gamechoice == "paper"):
        print("you win")
        print("i chose",gamechoice)
        print("you cose",userchoice)

    else:
        print("enter a valid choice")
        spgame()
        return
        
    spagain()