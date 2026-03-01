import string
from typing import List

from book import Book
from library_storate_strategy import LibraryStorageStrategy


class Library:
    def __init__(self, storage_strategy: LibraryStorageStrategy):
        self.__storage_strategy: LibraryStorageStrategy = storage_strategy
        self.__books: List[Book] = storage_strategy.load()
        self.__next_id: int = 1

    def __save_books(self):
        self.__storage_strategy.save(self.__books)

    def add_book(self, title: string, author: string, year: int):
        self.__books.append(Book(self.__next_id, title, author, year))
        self.__next_id = self.__next_id + 1
        self.__save_books()

    def remove_book(self, id: int) -> bool:
        for book in self.__books:
            if book.id == id:
                self.__books.remove(book)
                self.__save_books()
                return True

        return False

    def find_all_books(self) -> List[Book]:
        return self.__books.copy()

    def find_books_by_title(self, query: string) -> List[Book]:
        found: List[Book] = []

        for book in self.__books:
            if query in book.title:
                found.append(book)

        return found

    def find_books_by_author(self, query: string) -> List[Book]:
        found: List[Book] = []

        for book in self.__books:
            if query in book.author:
                found.append(book)

        return found
