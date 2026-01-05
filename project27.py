
import random


N_NUMBERS: int = 10
MIN_VALUE: int = 1
MAX_VALUE: int = 100

def main():
    """
    Generate a list of random numbers and print them.
    """
    # Generate a list of random numbers
    random_numbers = [random.randint(MIN_VALUE, MAX_VALUE) for _ in range(N_NUMBERS)]
    
    # Print the generated numbers
    print("Generated Random Numbers:", random_numbers)

# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()
