def main():
    print("Hello, welcome to the program!")  # Replacing the placeholder with a greeting

# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()


def main():
     name = input("What is your name? ")  # Get user input
     print(f"Hello, {name}!")  # Greet the user

# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()

def main():
     num1 = float(input("Enter the first number: "))
     num2 = float(input("Enter the second number: "))
     total = num1 + num2
     print(f"The sum of {num1} and {num2} is {total}")

# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()


def main():
    num = int(input("Enter a number for its multiplication table: "))
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()
