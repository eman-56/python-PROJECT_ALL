ADULT_AGE: int = 18  # U.S. adult age

def is_adult(age: int) -> bool:
    """
    Returns True if the age is greater than or equal to ADULT_AGE.
    """
    if age >= ADULT_AGE:
        return True
    return False

########## No need to edit code beyond this point :) ##########

def main():
    age: int = int(input("How old is this person?: "))
    print(is_adult(age))

if __name__ == "__main__":
    main()

