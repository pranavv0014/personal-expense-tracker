from datetime import datetime


class Expense:
    def __init__(self, amount, category, description):
        self.id = None
        self.amount = amount
        self.category = category
        self.description = description
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        expense = cls(
            data["amount"],
            data["category"],
            data["description"]
        )

        expense.id = data["id"]
        expense.date = data["date"]

        return expense