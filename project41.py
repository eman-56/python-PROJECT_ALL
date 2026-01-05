def get_name():
    """
    Prompts the user to enter their name. Defaults to 'Sophia' if no input is provided.
    """
    name = input("Enter your name (or press Enter to use the default name): ")
    return name if name else "Sophia"

# There is no need to edit code beyond this point

def main():
    """
    Main function to retrieve a name and display a greeting.
    """
    name = get_name()  # get_name() will return a string which we store to the 'name' variable here
    print("Howdy", name, "! 🤠")

if __name__ == '__main__':
    main()

