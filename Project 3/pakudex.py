# import from pakuri
from pakuri import Pakuri

# exception twhen a pakuri with the same species already exists
class DuplicateSpeciesError(Exception):
    pass


# exception when no pakuri specified during species input
class NoneExistantPakuriError(Exception):
    pass

# class Pakudex
class Pakudex:

# define species array
    def __init__(self, capacity=20):
        self.capacity = capacity
        self.species_obj_arr = []
        self.species_str_arr = []

    # define get size
    def get_size(self):
        return len(self.species_obj_arr)

    # define capacity
    def get_capacity(self):
        return self.capacity

    # define species array
    def get_species_array(self):
        if self.get_size() > 0:
            return self.species_str_arr
        else:
            return None

    # define get stats with try catch. exception to be thrown when does not exist
    def get_stats(self, species):
        stats_arr = []
        try:
            if self.get_size() != 0:
                for idx, pakuri in enumerate(self.species_obj_arr[0:]):
                    if pakuri.get_species() == species and (idx + 1) <= self.get_size():
                        stats_arr.append(pakuri.get_attack())
                        stats_arr.append(pakuri.get_defense())
                        stats_arr.append(pakuri.get_speed())
                        return stats_arr
                        break
                    elif idx + 1 == self.get_size():
                        raise NoneExistantPakuriError('Error: No such Pakuri!')
                    else:
                        continue
            else:
                raise NoneExistantPakuriError('Error: No such Pakuri!')
        except NoneExistantPakuriError as exception:
            print(exception)
            return None

    # define sorts function
    def sort_pakuri(self):
        if self.get_size() > 0:
            self.species_str_arr.sort()
            print('Pakuri have been sorted!')
        else:
            return None

# define add function, adds a pakuri to the pakudex with try catch on duplicate entry
    def add_pakuri(self, species):
        try:
            for pakuri in self.species_obj_arr:
                if pakuri.get_species() == species:
                    raise DuplicateSpeciesError('Error: Pakudex already contains this species!')
            if len(self.species_obj_arr) < self.capacity:
                self.species_obj_arr.append(Pakuri(species))
                self.species_str_arr.append(species)
                print(f'Pakuri species {species} successfully added!')
                return True
        except DuplicateSpeciesError as exception:
            print(exception)
            return False

# define evolve function, evolves a pakuri with try catch on does not exist for entry
    def evolve_species(self, species):
        try:
            if self.get_size() != 0:
                for idx, pakuri in enumerate(self.species_obj_arr[0:]):
                    if pakuri.get_species() == species and (idx + 1) <= self.get_size():
                        pakuri.evolve()
                        return True
                        break
                    elif idx + 1 == self.get_size():
                        raise NoneExistantPakuriError('Error: No such Pakuri!')
                    else:
                        continue
            else:
                raise NoneExistantPakuriError('Error: No such Pakuri!')
        except NoneExistantPakuriError as exception:
            print(exception)
            return False
