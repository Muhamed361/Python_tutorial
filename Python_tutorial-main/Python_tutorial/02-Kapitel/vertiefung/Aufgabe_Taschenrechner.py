zahl1 = float(input("Gib die erste Zahl ein: "))
zahl2 = float(input("Gib die zweite Zahl ein: "))

print(f"{zahl1} + {zahl2} = {zahl1 + zahl2}")
print(f"{zahl1} - {zahl2} = {zahl1 - zahl2}")
print(f"{zahl1} * {zahl2} = {zahl1 * zahl2}")

if zahl2 != 0:
    print(f"{zahl1} / {zahl2} = {zahl1 / zahl2}")
else:
    print("Division durch 0 ist nicht möglich.")
