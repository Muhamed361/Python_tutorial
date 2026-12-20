augenzahl = int(input("Gib eine Augenzahl von 1 bis 6 ein: "))

if 1 <= augenzahl <= 6:
    gegenueber = 7 - augenzahl
    print(f"Die gegenüberliegende Seite ist: {gegenueber}")
else:
    print("Ungültige Eingabe! Bitte eine Zahl zwischen 1 und 6 eingeben.")
