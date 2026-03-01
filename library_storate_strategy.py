import json
from abc import ABC, abstractmethod
from dataclasses import asdict
from typing import List

from book import Book


class LibraryStorageStrategy(ABC):
    @abstractmethod
    def load(self) -> List[Book]:
        pass

    @abstractmethod
    def save(self, books: List[Book]):
        pass


class JsonFileLibraryStorageStrategy(LibraryStorageStrategy):
    def __init__(self, file_path: str):
        self.__file_path = file_path

    def load(self) -> List[Book]:
        with open(self.__file_path, "r") as file:
            return [Book(**item) for item in json.load(file)]

    def save(self, books: List[Book]):
        with open(self.__file_path, "w", encoding="UTF-8") as file:
            json.dump([asdict(book) for book in books], file, indent=4, ensure_ascii=False)