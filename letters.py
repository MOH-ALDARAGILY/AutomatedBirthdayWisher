import random


class Letters:
    def __init__(self, directory):
        self._letters = []
        if directory.is_dir():
            try:
                for file_path in directory.iterdir():
                    if file_path.is_file():
                        with open(file_path, "r") as file:
                            self._letters.append(file.read())
            except Exception as error:
                print(f"An unexpected error occurred: {error}")

    def get_random_letter(self):
        return random.choice(self._letters)
