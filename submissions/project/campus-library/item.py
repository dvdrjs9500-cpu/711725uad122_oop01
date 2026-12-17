from abc import ABC, abstractmethod


class Item(ABC):
    def __init__(self, title, author):
        self.title = title
        self.author = author

    @abstractmethod
    def describe(self):
        pass

    @abstractmethod
    def loan_days(self):
        pass

    def __str__(self):
        return self.describe()

    def __eq__(self, other):
        if type(self) is not type(other):
            return NotImplemented
        return self.title == other.title and self.author == other.author