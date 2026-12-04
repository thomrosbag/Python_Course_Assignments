import random

bord = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

#---------------------------------------------------------------#

# Alle functies gedefineerd
def toon_bord():
    print(bord[0], "|", bord[1], "|", bord[2])
    print("---------")
    print(bord[3], "|", bord[4], "|", bord[5])
    print("---------")
    print(bord[6], "|", bord[7], "|", bord[8])

def speler_zet():
    while True:
        keuze = input("Choose a square (1-9): ").strip()
        if not keuze.isdigit():
            print("Please enter a number!")
        elif not 1 <= int(keuze) <= 9:
            print("Choose a number between 1 and 9!")
        elif bord[int(keuze) - 1] in ("X", "O"):
            print("This square is already taken!")
        else:
            bord[int(keuze) - 1] = "X"
            break


def computer_zet():
    vrije_vakjes = [i for i in range(9) if bord[i] not in ("X", "O")]

    if vrije_vakjes:
        bord[random.choice(vrije_vakjes)] = "O"


def controleer_winnaar(teken):
    winnende_combinaties = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winnende_combinaties:
        if bord[a] == bord[b] == bord[c] == teken:
            return True

    return False

def uitleg_spelregels():
    print("#-#-#-#-#-#-#-#-#-#-#-#")
    print("#-#-#-#-#-#-#-#-#-#-#-#")
    print("#-#-#-Tic-Tac-Toe-#-#-#")
    print("#-#-#-#-#-#-#-#-#-#-#-#")
    print("#-#-#-#-#-#-#-#-#-#-#-#")
    print("")
    print("Welcome, adventurer, to the wonderful game of tic-tac-toe!")
    print("")
    print("Let's take a moment to go over the rules and how this game works?")
    print("")
    print("In a moment you will see a 3-by-3 ''square'' board.")
    print("The goal of the game is to get 3 of your chosen mark (either an X or an O) in a row before I do.")
    print("the squares of the board are marked by numbers. Just tell the computer")
    print("the number of the square you want your mark and he'll put it there.")
    print("")

#---------------------------------------------------------------#

uitleg_spelregels()

ready = input("Are you ready? (yes/no): ").strip().lower()

# Hier begint de gameplay loop
while ready not in ("yes", "no"):
    ready = input("Please enter yes or no: ").strip().lower()

if ready == "yes":
    opnieuw = "yes"
    while opnieuw == "yes":

        # Reset het speelbord voor een nieuw potje
        bord[:] = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
        toon_bord()
        while True:
            speler_zet()
            toon_bord()
            print("\n" + "#=" * 15 + "\n")
            if controleer_winnaar("X"):
                print("Congratulations! You win!")
                break
            if all(vak in ("X", "O") for vak in bord):
                print("It's a draw!")
                break
            computer_zet()
            toon_bord()
            print("\n" + "#=" * 15 + "\n")
            if controleer_winnaar("O"):
                print("The computer wins!")
                break
        opnieuw = input("Play again? (yes/no): ").strip().lower()
        while opnieuw not in ("yes", "no"):
            opnieuw = input("Please enter yes or no: ").strip().lower()

else:
    print("Maybe next time!")
