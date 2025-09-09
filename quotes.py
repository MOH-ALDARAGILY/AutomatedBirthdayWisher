import random


class Quotes:
    def __init__(self, file_path):
        self._quotes = []
        if file_path.is_file():
            try:
                with open(file_path, "r") as file:
                    for line in file:
                        self._quotes.append(line.strip())
            except Exception as error:
                print(f"An unexpected error occurred: {error}")

    def get_random_quote(self):
        return random.choice(self._quotes)
