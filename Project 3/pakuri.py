class Pakuri:

    # initialize the pakuri object with species attribute
    def __init__(self, species):
        self.species = species
        self.attack = (len(species) * 7) + 9
        self.defense = (len(species) * 5) + 17
        self.speed = (len(species) * 6) + 13

    # returns the species of the critter
    def get_species(self):
        return self.species

    # returns the attack values for this critter
    def get_attack(self):
        return self.attack

    # returns the defense value for this critter
    def get_defense(self):
        return self.defense

    # returns the speed of this critter
    def get_speed(self):
        return self.speed

    # changes the attack values for this critter to new_attack
    def set_attack(self, new_attack):
        self.attack = new_attack

    # evolve the critter
    def evolve(self):
        self.attack = self.attack*2
        self.defense= self.defense*4
        self.speed = self.speed*3
