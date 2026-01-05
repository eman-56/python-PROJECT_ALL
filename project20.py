def main():
    # Define a list of values (or collect it from user input if needed)
    lst = [1, 2, 3, 4, 5]

    # Print the last element using two methods
    print(lst[len(lst) - 1])  # First method: Using the length of the list
    print(lst[-1])  # Second method: Using negative indexing (more Pythonic)

# This line is required to call the main() function
if __name__ == '__main__':
    main()
