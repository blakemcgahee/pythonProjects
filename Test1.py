elif MenuChoice == 3:
    species = input("Enter the name of the species to add : ")
    if obj.get_size() == obj.get_capacity():
        print("Error: Pakudex is full!")
    elif obj.add_pakuri(species):
        pass
    else:
        print("Error: Pakudex already contains this species!")

elif MenuChoice == 3:
    if obj.get_size() == obj.get_capacity():
        print("Error: Pakudex is full!")
    elif obj.add_pakuri(species)
        species = input("Enter the name of the species to add : ")
        pass
    else:
        print("Error: Pakudex already contains this species!")
