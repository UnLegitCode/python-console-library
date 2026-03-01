import string
from dataclasses import dataclass


@dataclass
class Book:
    id: int
    title: string
    author: string
    year: int

    def get_properties(self):
        return [str(self.id), self.title, self.author, str(self.year)]