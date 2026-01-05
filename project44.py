def print_divisors(num: int):
    print(f"Here are the divisors of {num}:")
    for i in range(1, num + 1):  # Start from 1 to num inclusive
        if num % i == 0:  # If i is a divisor of num
            print(i)

def main():
    num = int(input("Enter a number: "))
    print_divisors(num)

# There is no need to edit code beyond this point

if __name__ == '__main__':
    main()
