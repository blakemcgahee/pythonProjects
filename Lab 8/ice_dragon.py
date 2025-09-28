# import class from file
from dragon import Dragon

class IceDragon(Dragon):
    def __init__(self, name, image):
        super().__init__(name, image)

    # define can breathe fire for print statement
    def can_breathe_fire(self):
        return False