#we beginnen weer met een import van de random aoals altijd! -#
import random
random.randint(1, 50)

#-deze lijnen zijn bedoeld om het spel opnieuw te laten beginnen-#
opnieuw = "yes"
while opnieuw == "yes":

#-De computer kiest een geheim getal tussen 1 en 50-#
    geheim_getal = random.randint(1, 50)

#================================================================#

#-Vraag eerst om invoer als tekst
    invoer = input("Guess a number between 1 and 50: ")

#-Blijf opnieuw vragen zolang de invoer geen geldig getal is
    while not invoer.isdigit():
        print("That's not a number!")
        invoer = input("Try again: ")

#-Zet de gecontroleerde invoer om naar een integer
    keuze = int(invoer)

#-om het een beetje moeilijker te maken, de speler heeft maar 5 pogingen-#
    pogingen = 1
    max_pogingen = 5

#================================================================#

#-hier krijgen we de berekening om het getal te vergelijken-#
    while keuze != geheim_getal and pogingen < max_pogingen:
        if keuze < geheim_getal:
            print("Higher!")
        elif keuze > geheim_getal:
            print("Lower!")
        

    #- deze lijn laat zien hoeveel pogingen er nog over zijn-#
        print(f"Attempts left: {max_pogingen - pogingen}")
        print("#====================#")

    #-Vraag een nieuwe gok en tel die mee-#
        keuze = int(input("Try again: "))
        pogingen += 1

#================================================================#

#-met deze code word het spel afgesloten-#
    if keuze == geheim_getal:
        print(f"Congratulations! You won in {pogingen} attempts!")
    else:
        print(f"Game over! The number was {geheim_getal}.")

    #-Vraag na ELKE ronde of de speler opnieuw wil spelen-#
    opnieuw = input("Play again? (yes/no): ").strip().lower()
    print("#====================#")