def main():
    num: int = 7  # Define num as 7
    num = subtract_seven(num)  # Call subtract_seven function
    print("This should be zero:", num)  # Print the result (0 expected)

def subtract_seven(num: int) -> int:
    """
    Subtracts 7 from the given number and returns the result.
    """
    num = num - 7  # Subtract 7
    return num  # Return the result

# There is no need to edit code beyond this point

if __name__ == '__main__':
    main()
