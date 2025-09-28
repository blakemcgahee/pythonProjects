# define class cow and defined functions
class Cow:
    # Define function to initializes a cow object with name and image to be None
    def __init__(self, name) -> None:
        self.name = name
        self.image = None

    # Returns the name of the cow
    def get_name(self):
        return self.name

    # Returns the image used to display the cow
    def get_image(self):
        return self.image

    # Sets the image used to display the cow.
    def set_image(self, image):
        self.image = image
