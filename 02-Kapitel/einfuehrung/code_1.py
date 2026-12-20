def main() -> None:
    """
    Benutzereingaben.
    """
    name: str = input("Wie heißt du? ")
    print(f"Hallo {name}!")

    alter_text: str = input("Wie alt bist du? ")
    alter: int = int(alter_text)
    print(f"In zehn Jahren bist du {alter + 10} Jahre alt.")


if __name__ == "__main__":
    main()