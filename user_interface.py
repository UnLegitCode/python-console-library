from typing import List

from book import Book
from library import Library


class UserInterface:
    def __init__(self, library: Library):
        self.__library = library

    @staticmethod
    def __print_books(books: List[Book]):
        UserInterface.__print_book_properties([book.get_properties() for book in books])

    @staticmethod
    def __print_book_properties(books: List[List[str]]):
        columns = ["ID", "Название", "Автор", "Год выпуска"]

        if len(books) == 0:
            print("Таблица пуста")
            return

        sizes: list[int] = []

        for i in range(len(columns)):
            size = len(columns[i])

            for row in books:
                size = max(size, len(row[i]))

            sizes.append(size + 2)

        UserInterface.__print_separation_line(sizes)

        for i in range(len(columns)):
            leftSpaces = (sizes[i] - len(columns[i])) // 2
            rightSpaces = sizes[i] - leftSpaces - len(columns[i])

            print(f"|{' ' * leftSpaces}{columns[i]}{' ' * rightSpaces}", end='')

        print('|')
        UserInterface.__print_separation_line(sizes)

        for i in range(len(books)):
            row = books[i]

            for j in range(len(columns)):
                leftSpaces = (sizes[j] - len(row[j])) // 2
                rightSpaces = sizes[j] - leftSpaces - len(row[j])

                print(f"|{' ' * leftSpaces}{row[j]}{' ' * rightSpaces}", end='')

            print('|')
            UserInterface.__print_separation_line(sizes)

    @staticmethod
    def __print_separation_line(sizes: list[int]):
        for size in sizes:
            print(f'|{'-' * size}', end='')

        print('|')

    def ask_command(self):
        print("\nСписок команд:")
        print(" 1. Посмотреть список книг")
        print(" 2. Добавить книгу")
        print(" 3. Найти книгу")
        print(" 4. Удалить книгу")

        command = int(input("Введите команду: "))

        match command:
            case 1:
                self.__print_books(self.__library.find_all_books())
            case 2:
                self.__handle_add_book()
            case 3:
                self.__handle_find_book()
            case 4:
                self.__handle_remove_book()
            case _:
                print("Указана некорректная команда")

    def __handle_add_book(self):
        title = input("Введите название книги: ")
        author = input("Введите автора книги: ")
        year = int(input("Введите год выпуска книги: "))

        self.__library.add_book(title, author, year)

    def __handle_find_book(self):
        print("Список доступных фильтров поиска книг:")
        print(" 1. По названию")
        print(" 2. По автору")

        filter = int(input("Выберите фильтр: "))

        match filter:
            case 1:
                UserInterface.__print_books(self.__library.find_books_by_title(input("Укажите название книги: ")))
            case 2:
                UserInterface.__print_books(self.__library.find_books_by_author(input("Укажите автора книг: ")))
            case _:
                print("Фильтр указан некорректно")

    def __handle_remove_book(self):
        id = int(input("Укажите ID книги: "))

        self.__library.remove_book(id)