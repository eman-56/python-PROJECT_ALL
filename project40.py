def double(num: int) -> int:
    """
    Returns the double of the given number.
    """
    return num * 2

# There is no need to edit code beyond this point

def main():
    """
    Main function to get user input, double the number, and display the result.
    """
    try:
        num = int(input("Enter a number: "))
        num_times_2 = double(num)
        print("Double that is:", num_times_2)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if __name__ == '__main__':
    main()
