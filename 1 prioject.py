def main():
    print("Delete this line and write your code here!  :)")
# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()

"""
Program: add2numbers
--------------------
Another python program to get some practice with
variables.  This program asks the user for two
integers and prints their sum.
"""


def main():
    print("This program adds two numbers.")
#Get input from the user and convert it to integers
    num1 = int(input("Enter first number: ")) 
    num2 = int(input("Enter second number: "))
#calculate the total 
    total = num1 + num2
#print("The total is:",total)
    print("The total is " + str(total) + ".")


# This provided line is required at the end of
# Python file to call the main() function.
if __name__ == '__main__':
    main()