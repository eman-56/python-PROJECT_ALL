def main():
    """
    Loops through numbers from 0 to 9, checking if each is odd or even,
    and prints the result.
    """
    for i in range(10):
        if is_odd(i):
            print(f"{i} is odd")
        else:
            print(f"{i} is even")

def is_odd(value: int) -> bool:
    """
    Checks if a value is odd.
    Returns True if the value is odd, False otherwise.
    """
    return value % 2 == 1  # Simplified directly to a boolean return

# There is no need to edit code beyond this point

if __name__ == '__main__':
    main()

