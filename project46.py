def make_sentence(word, part_of_speech):
    # Check part_of_speech and generate the appropriate sentence
    if part_of_speech == 0:
        # noun
        print("I am excited to add this " + word + " to my vast collection of them!")
    elif part_of_speech == 1:
        # verb
        print("It's so nice outside today it makes me want to " + word + "!")
    elif part_of_speech == 2:
        # adjective
        print("Looking out my window, the sky is big and " + word + "!")
    else:
        # part_of_speech is invalid (not 0, 1, or 2)
        print("Part of speech must be 0, 1, or 2! Can't make a sentence.")

# There is no need to edit code beyond this point

def main():
    word = input("Please type a noun, verb, or adjective: ").strip()  # Added strip to remove extra spaces
    print("Is this a noun, verb, or adjective?")
    
    # Keep asking until a valid part of speech is provided
    while True:
        try:
            part_of_speech = int(input("Type 0 for noun, 1 for verb, 2 for adjective: "))
            if part_of_speech in [0, 1, 2]:
                break  # Exit the loop if the input is valid
            else:
                print("Invalid input. Please enter 0, 1, or 2.")
        except ValueError:
            print("Invalid input. Please enter a valid number (0, 1, or 2).")
    
    make_sentence(word, part_of_speech)

if __name__ == '__main__':
    main()
