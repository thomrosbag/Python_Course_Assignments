def printline():
    print("#----------------------------------------------------------------#")

def titleart():
    print("########################################")
    print("#--------------------------------------#")
    print("#-----------TEST OFF MERIT-------------#")
    print("#--------------------------------------#")
    print("########################################")

#----------------------------------------------------------------#

titleart()

#----------------------------------------------------------------#
print("Welcome, mortal...")
print("")
print("Before you lies a test of wits and intellect.")
print("May you succeed, then I shall grant you immense power!")
print("But if you lose...")
print("")
print("...")
print("")
print("Then you must forfeit your soul to me...")
printline()
#----------------------------------------------------------------#

speler = input("Are you ready, mortal? (yes/no): ").strip().lower()

if speler == "yes":
    printline()
    print("Good...")

    uitleg = input("Would you like me to explain the rules? (yes/no): ").strip().lower()

    if uitleg == "yes":
        print("")
        printline()
        print("I have chosen a secret code of four different digits.")
        print("You must discover the code.")
        print("I shall tell you how many digits are correct...")
        print("And how many are in the wrong position.")
        print("But... Be wary... for you shall only be given 10 attempts")
        printline()
        print("")
speler = input("Do you understand my rules, mortal? (yes/no): ").strip().lower()

if speler == "no":
    printline()
    print("I have chosen a secret code of four different digits.")
    print("You must discover the code.")
    print("I shall tell you how many digits are correct...")
    print("And how many are in the wrong position.")
    print("But... Be wary... for you shall only be given 10 attempts")
    printline()
speler = input("Do you understand my rules, mortal? (yes/no): ").strip().lower()

if speler == "yes":

    printline()
    print("Then let the trial begin...")
    # Hier begint straks jouw Mastermind-spel

import random

opnieuw = "yes"

while opnieuw == "yes":
    

    cijfers = random.sample("123456789", 4)
    geheime_code = "".join(cijfers)


    pogingen = 0
    max_pogingen = 10

    while pogingen < max_pogingen:
        gok = input("Guess the 4-digit code: ")

    
        while len(gok) != 4 or not gok.isdigit():
            print("Invalid code! Enter exactly 4 digits.")
            gok = input("Try again: ")

    
        pogingen += 1

    
        juiste_plek = 0

        for positie in range(4):
            if gok[positie] == geheime_code[positie]:
                juiste_plek += 1

        print(f"Correct digits in the right position: {juiste_plek}")
        print(f"Attempts left: {max_pogingen - pogingen}")

        if gok == geheime_code:
            print("Congratulations! You cracked the code!")
            break

    gok[0]  # Eerste cijfer
    gok[1]  # Tweede cijfer
    gok[2]  # Derde cijfer
    gok[3]  # Vierde cijfer

    len(gok) == 4 and gok.isdigit()


    while len(gok) != 4 or not gok.isdigit():
        print("Invalid code! Enter exactly 4 digits.")
        gok = input("Try again: ")


    juiste_plek = 0


    for positie in range(4):
        if gok[positie] == geheime_code[positie]:
            juiste_plek += 1

    print(f"Correct digits in the right position: {juiste_plek}")



    if pogingen == max_pogingen and gok != geheime_code:
        #printline()
        print("YOU LOSE! YOUR SOUL BELONGS TO ME!")
        #printline()
        print("*You feel the ground shake beneath you as your vision darkens...*")
        print("*With your final strength, you manage to demand a rematch.*")

    opnieuw = input("Play again? (yes/no): ").strip().lower()