def main() -> None:
    nameP = input("Wie heißt dieses Produkt?")
    preisP = int(input("Wie teuer ist dieses Produkt?"))
    anzahlP = int(input("Wie viele möchtest du haben?"))
 
    
    Gesamtpreis = preisP * anzahlP

    print(f"Produkt {nameP}")
    print(f"Gesamtpreis: {Gesamtpreis:.2f} Euro")
    
    if Gesamtpreis >= 50:
       rabatt = Gesamtpreis * 0.10
       endpreis = Gesamtpreis - rabatt
       print(f"Rabatt. {rabatt:.2f}")
    else:
        endpreis = Gesamtpreis
        
        
        print(f"Endpreis: {endpreis:.2f} Euro")
        
    
if __name__ == "__main__":
    main()    
    