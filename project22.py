  # Define a constant for maximum length
MAX_LENGTH = 3

def main():
    # Get the list from the user
    lst = get_lst()
    # Shorten the list if necessary
    shorten(lst)

def shorten(lst):
    # Remove elements from the list until it has at most MAX_LENGTH elements
    while len(lst) > MAX_LENGTH:
        last_elem = lst.pop()
        print("Removed:", last_elem)

def get_lst():
    """
    Prompts the user to enter one element of the list at a time and returns the resulting list.
    """
    lst = []
    elem = input("Please enter an element of the list or press enter to stop: ")
    while elem != "":
        lst.append(elem)
        elem = input("Please enter an element of the list or press enter to stop: ")
    return lst

# This line calls the main function when the file is run
if __name__ == '__main__':
    main()
