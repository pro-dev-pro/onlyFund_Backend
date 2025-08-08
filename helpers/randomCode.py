import random
import string


class randomCode:
    def __init__(self):
        pass

    def generate(self):
        character = string.ascii_uppercase + string.digits
        random_code = [random.choice(character) for _ in range(6)]
        string_code = "".join(random_code)

        return string_code
