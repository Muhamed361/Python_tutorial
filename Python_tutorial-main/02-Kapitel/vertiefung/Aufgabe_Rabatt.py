preis = float(input("Gib den Preis ein: "))
prozent = float(input("Gib den Rabatt in Prozent ein: "))

rabatt = preis * prozent / 100
neuer_preis = preis - rabatt

print(f"Rabatt: {rabatt:.2f} €")
print(f"Neuer Preis: {neuer_preis:.2f} €")
