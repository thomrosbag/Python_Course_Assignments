import random


# de lijst met woorden.
theropoden = [
    "allosaurus",
    "tyrannosaurus",
    "spinosaurus",
    "baryonyx",
    "carnotaurus",
    "ceratosaurus",
    "velociraptor",
    "dilophosaurus",
    "acrocanthosaurus",
    "carcharodontosaurus",
    "concavenator",
    "tyrannotitan",
    "giganotosaurus",
    "suchomimus",
    "meraxes",
    "therizinosaurus",
    "torvosaurus",
    "tarbosaurus",
    "abelisaurus",
    "deinocheirus",
    "majungasaurus",
    "irritator",
    "eoraptor",
    "herrerrasaurus"
    ]


# de aangemaakte functies
def toon_woord(geheim_woord, geraden_letters):
    for teken in geheim_woord:
        if teken in geraden_letters:
            print(teken.upper(), end=" ")
        else:
            print("_", end=" ")
    print()


def check_user_victory(geheim_woord, geraden_letters):
    return all(teken in geraden_letters for teken in geheim_woord)


def ask_user_input():
    letter = input("Guess a letter: ").strip().lower()

    while len(letter) != 1 or not letter.isalpha():
        print("Please enter one letter.")
        letter = input("Guess a letter: ").strip().lower()

    return letter


def verwerk_input(letter, geheim_woord, geraden_letters, pogingen):

    if letter in geraden_letters:
        print("You already guessed that letter!")

    else:
        geraden_letters.append(letter)

        if letter in geheim_woord:
            print("Correct letter!")
            print("Keep going!")
        else:
            print("Wrong letter!")
            print("Keep going, you got this.")
            pogingen -= 1

    return pogingen


def uitleg_spelregels():
    print("Welcome to THEROPOD HANGMAN!")
    keuze = input("Would you like to read the rules? (yes/no): ").strip().lower()

    if keuze == "yes":
        print("")
        print("Alright, listen up.")
        print("The computer chooses a random theropod.")
        print("Guess its name, one letter at a time.")
        print("Correct letters will be revealed.")
        print("You have 5 incorrect guesses.")
        print("Guess the entire name to win!")

        input("\nPress Enter to start the game...")


def speel_galgje():

    # Voorbereiding van een nieuw spel
    geheim_woord = random.choice(theropoden)
    pogingen = 5
    geraden_letters = []

    # Toon het lege woord
    toon_woord(geheim_woord, geraden_letters)

    # Hoofdloop van het spel
    while pogingen > 0:
        letter = ask_user_input()
        print("")
        pogingen = verwerk_input(letter, geheim_woord, geraden_letters, pogingen)
        toon_woord(geheim_woord, geraden_letters)

        # Controleer of de speler gewonnen heeft
        if check_user_victory(geheim_woord, geraden_letters):
            print(f"Congratulations! You guessed {geheim_woord.title()}!")
            break
        
        print(f"{pogingen} attempts left")

    # Controleer of de speler verloren heeft
    if pogingen == 0:
        print(f"Game over! The theropod was {geheim_woord.title()}!")
        print("")


# Hier begint het programma
uitleg_spelregels()

while True:
    speel_galgje()
    opnieuw = input("Play again? (yes/no): ").strip().lower()
    if opnieuw != "yes":
        break