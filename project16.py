def main():
    # Creates a list of numbers
    numbers = [1, 2, 3, 4]
    
    # Loop through the indices of the list and double each element
    for i in range(len(numbers)):
        elem_at_index = numbers[i]  # Get the element at index i in the numbers list
        numbers[i] = elem_at_index * 2  # Set the element at index i to double its value
    
    print(numbers)  # This should print the doubled list

# This provided line is required at the end of the Python file to call the main() function.
if __name__ == '__main__':
    main()
