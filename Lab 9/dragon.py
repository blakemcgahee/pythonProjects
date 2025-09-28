# import class from file
from cow import Cow


# set class variables
class Dragon(Cow):
    def __init__(self, name, image):
        super().__init__(name)
        self.set_image(image)

    # define can breathe fire for print statement
    def can_breathe_fire(self):
        return True
