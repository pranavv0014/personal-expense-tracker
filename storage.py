import json
import os


class Storage:
    def __init__(self, filename="expenses.json"):
        self.filename = filename

    def save(self, expenses):
        data = [expense.to_dict() for expense in expenses]

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):
        if not os.path.exists(self.filename):
            return []

        with open(self.filename, "r") as file:
            data = json.load(file)

        return data