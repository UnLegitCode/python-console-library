from library import Library
from library_storate_strategy import JsonFileLibraryStorageStrategy
from user_interface import UserInterface

if __name__ == '__main__':
    library_storage = JsonFileLibraryStorageStrategy(input("Введите путь к файлу-хранилищу: "))
    library = Library(library_storage)
    user_interface = UserInterface(library)

    while True:
        user_interface.ask_command()