def main() -> None:
    preis: float = 8.50
    anzahl: int = 4
    Gesamtpreis = preis * anzahl
    
    print(f"Du kaufst {anzahl} Tickets")
    print(f"Das kostet {Gesamtpreis} Euro")
    print(type(Gesamtpreis))
    
    
if __name__ == "__main__":
    main()
    
    