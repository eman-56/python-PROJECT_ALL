def main():
    # Create an empty list to store values
    lst = []

    # Get the initial value from the user
    val = input("Enter a value: ")

    # Loop until the user enters an empty value
    while val:
        lst.append(val)  # Add the value to the list
        val = input("Enter a value: ")  # Get the next value

    # Print the collected list
    print("Here's the list:", lst)

# This line calls the main function when the file is run
if __name__ == '__main__':
    main()
