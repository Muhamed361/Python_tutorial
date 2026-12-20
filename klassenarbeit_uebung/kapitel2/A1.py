def main() -> None:
    name = input("Wie heißt du?")
    alter_text = input("Wie alt bist du?")
    
    alter = int(alter_text)
    nach5Jahren = alter + 5
    
    print(f"In 5 Jahren bist {nach5Jahren} Jahre alt")
    
    
if __name__ == "__main__":
    main()