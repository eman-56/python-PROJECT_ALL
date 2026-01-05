import math

def print_divisors(num: int):
    print(f"Here are the divisors of {num}:")
    for i in range(1, int(math.sqrt(num)) + 1):  # Loop from 1 to sqrt(num)
        if num % i == 0:  # If i is a divisor of num
            print(i)
            if i != num // i:  # Avoid printing the square root twice if it's a perfect square
                print(num // i)

def main():
    num = int(input("Enter a number: "))
    print_divisors(num)

# There is no need to edit code beyond this point

if __name__ == '__main__':
    main()