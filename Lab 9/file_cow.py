# import class from file
from cow import Cow

# set class variables
class FileCow(Cow):
    def __init__(self, name, image):
        super().__init__(name)
        self.set_image(image)
        raise
        print("MOOOOO!!!!!!")

    def set_image(self, image):
        raise
        print("Cannot reset FileCow Image")

