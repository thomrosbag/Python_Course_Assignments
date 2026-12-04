#-In deze code heb ik een spelletje gemaakt. Steen papier schaar. Met een kleine easter egg!-#

#====================================================================#

#-Ik begin met een Import van de module random en de keuzes van het spel te defineren.-#
import random
keuzes = ["rock", "paper", "scissors"]

#====================================================================#

#-deze lijnen zijn bedoeld om het spel opnieuw te laten beginnen-#
opnieuw = "yes"
while opnieuw == "yes":

#====================================================================#

# random.choice kiest willekeurig één item uit de lijst keuzes.
# De gekozen waarde wordt opgeslagen in de variabele computer.
    computer = random.choice(keuzes)

#====================================================================#

#-in deze stap vraag ik de user om een keuze te maken uit de opties-#
#-zo kan ik later de keuze van de user en de computer vergelijken-#
#-ik heb het zo gemaakt dat als de user een input geeft die niet herkend word het spel niet verder speelt-#
#-de eerste hint naar onze easter egg word hier al genoemd-# 
    speler = input("Choose rock, paper or scissors: ").strip().lower()
    while speler not in keuzes and speler != "dinosaur":
        print("Unknown choice, please choose again.")
        speler = input("Choose rock, paper or scissors: ").strip().lower()

#====================================================================#

#-hier is onze easteregg dan!-#
    if speler == "dinosaur":
        print("DINOSAUR WINS! EXTINCTION EVENT!")

#====================================================================#

#-Hieronder vinden we de vergelijking en, #
#-De uitkomst bij gelijkspel-#
    elif speler == computer:
        print("Ah, a worthy opponent, IT'S A TIE! Want to go again?")

#====================================================================#

#-nu printen we de uitkomst bij een winnaar-#
    elif speler == "rock" and computer == "scissors":
        print("Rock crushes scissors! You win!")
    elif speler == "scissors" and computer == "paper":
        print("Scissors cut paper! You win!")
    elif speler == "paper" and computer == "rock":
        print("Paper covers rock! You win!")

#-nu gaan we de verlies voorwaarde simpel houden-#
    elif computer == "rock" and speler == "scissors":
        print("Rock crushes scissors! You lose!")
    elif computer == "scissors" and speler == "paper":
        print("Scissors cut paper! You lose!")
    elif computer == "paper" and speler == "rock":
        print("Paper covers rock! You lose!")

#-Vraag na ELKE ronde of de speler opnieuw wil spelen-#
    opnieuw = input("Play again? (yes/no): ").strip().lower()