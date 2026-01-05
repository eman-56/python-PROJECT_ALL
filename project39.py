def count_even(lst):
    """
    Returns number of even numbers in list.
    >>> count_even([1, 2, 3, 4])
    2
    >>> count_even([1, 3, 5, 7])
    0
    """
    count = 0  # Stores the count of even numbers in the list
    for num in lst:  # Loop through the numbers in the list
        if num % 2 == 0:  # If the current number is even
            count += 1  # Increment the count by 1
    return count  # Return the count of even numbers

def get_list_of_ints():
    """
    Reads in integers until the user presses enter and returns the resulting list.
    """
    lst = []  # Make an empty list to store integers
    user_input = input("Enter an integer or press enter to stop: ")  # Get user input
    while user_input != "":  # While the user doesn't press enter...
        try:
            lst.append(int(user_input))  # Try converting input to an integer and add it to the list
        except ValueError:
            print("Please enter a valid integer.")  # Handle non-integer input gracefully
        user_input = input("Enter an integer or press enter to stop: ")  # Get the next input
    return lst

def main():
    """
    Main function to get a list of integers from the user
    and print the count of even numbers in the list.
    """
    lst = get_list_of_ints()
    even_count = count_even(lst)  # Call count_even and store the result
    print(f"The number of even numbers is: {even_count}")  # Print the result

if __name__ == '__main__':
    main()
