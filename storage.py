import pickle
from models import AddressBook


def save_data(book, filename="addressbook.pkl"):
    """Зберігає адресну книгу у файл"""
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename="addressbook.pkl"):
    """Завантажує книгу з файлу або створює нову, якщо файл відсутній"""
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()
