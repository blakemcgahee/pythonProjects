# Import from file and function
import sys
from heifer_generator import HeiferGenerator


# Define function to get cows
def list_cows():
    return HeiferGenerator.get_cows()


# Devine function to iterate through cows and return one cow.
def find_cow(name):
    cows = list_cows()
    for cow in cows:
        if cow.name == name:
            return cow

    return None


# Define main function
def main(args):
    cows = list_cows()

    # Print cow list
    if args[1] == '-1' or args[1] == '-l':
        print(f"Cows available: {' '.join([cow.name for cow in cows])}")
        print(f"File cows available:  turkey moose turtle tux ")

    elif args[1] == '-f':
        print(f'Could not find {args[2]} cow!')

    # Pick a cow
    elif args[1] == '-n':
        cow = find_cow(args[2])
        if cow:
            print()
            message = ' '.join(args[3:])
            print(message)
            print(cow.image)
            print()
            # updated for breathe fire or not
            if cow.get_name() == "dragon":
                print("This dragon can breathe fire.")
            elif cow.get_name() == "ice-dragon":
                print("This dragon cannot breathe fire.")

        # if invalid name
        else:
            print(f'Could not find {args[2]} cow!')


    # Print default cow with message
    else:
        print()
        message = ' '.join(args[1:])
        print(message)
        print(cows[0].image)


if __name__ == "__main__":
    main(sys.argv)
