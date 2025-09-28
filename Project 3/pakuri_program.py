# import from pakudex
import pakudex as pd

# define menu options
def printMenu():
    print("\nPakudex Main Menu\n-----------------")
    print("1. List Pakuri\n2. Show Pakuri\n3. Add Pakuri\n4. Evolve Pakuri")
    print("5. Sort Pakuri\n6. Exit")

# define main function and welcome statement
def main():
    global maxCap
    print("Welcome to Pakudex : Tracker Extraordinaire!")

# while look for valid entry
    while True:
        try:
            maxCap = int(input("Enter max capacity of the Pakudex: "))
            if maxCap > 0:
                break
            else:
                print("Please enter a valid size.")
        except ValueError:
            print("Please enter a valid size.")
            continue

# print message for confirmation
    obj = pd.Pakudex(maxCap)
    print("The Pakudex can hold ", maxCap, " species of Pakuri.")

# menu while loop for user input and options
    MenuChoice: int = 0
    while MenuChoice != '6':
        printMenu()
        MenuChoice = input("\nWhat would you like to do? ")

# menu option number 1, list species
        if MenuChoice == '1':
            if obj.get_species_array() is None:
                print("No Pakuri in Pakudex yet!")
            else:
                i = 1
                for x in obj.get_species_array():
                    print(i, ".", x.get_species())
                    i = i + 1

        # menu option number 2, enter name of species to display
        elif MenuChoice == '2':
            species = input("Enter the name of the species to display : ")
            stats = obj.get_stats(species)
            if stats is None:
                pass
            else:
                print("Species : ", species)
                print("Attack : ", stats[0])
                print("Defence : ", stats[1])
                print("Speed : ", stats[2])

        # menu option number 3, add species and catch if pakudex is full
        elif MenuChoice == '3':
            if obj.get_size() == obj.get_capacity():
                print("Error: Pakudex is full!")
            else:
                species = input("Enter the name of the species to add : ")
                if obj.add_pakuri(species):
                    pass
                else:
                    print("Error: Pakudex already contains this species!")

        # menu option number 4, enter species to evolve
        elif MenuChoice == '4':
            species = input("Enter the name of the species to evolve : ")
            if obj.evolve_species(species):
                print(species, " has evolved.")
            else:
                print("Error: No such Pakuri!")

        # menu option number 5, sort
        elif MenuChoice == '5':
            obj.sort_pakuri()
            print("Pakuri have been sorted!")

        # menu option number 6, exit
        elif MenuChoice == '6':
            print("Thanks for using Pakudex! Bye!")

        # menu option selection invalid
        else:
            print("Unrecognized menu selection!")


# calling main()
if __name__ == "__main__":
    main()
