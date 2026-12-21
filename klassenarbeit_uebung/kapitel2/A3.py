import random

def main() -> None:
    zahl = random.randint(1, 50)
    
    name = input("Wie heißt du?")
    tipp = int(input("Rate die Zahl: "))
    
    if tipp == zahl:
        print(f"Super, {name}! Du hast richtig geraten!")
    elif tipp < zahl:
        print(f"Leider falsch, {name}! Deine Zahl ist zu niedrig.")
        print(f"Die richtige Zahl war {zahl}.")
    else:
        print(f"Leider falsch; {name}! Deine Zahl war zu hoch.")
        
if __name__ == "__main__":
    main()