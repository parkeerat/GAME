def spagain():
    while True:
        from sp import spgame
        print("do you wish to play again")
        sps = input("yes or no").lower()

        if sps == "yes" :
            print("may luck be with you")
            spgame()
            return

        elif sps == "no" :
            print("thanks for playing")
            return

        else :
            print("answer only with yes or a no")
            