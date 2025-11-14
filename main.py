from storage import load_data, save_data
from models import Name, Phone, Record


def main():
    book = load_data()
    print("Адресну книгу завантажено!")

    while True:
        command = input("Введіть команду (add/show/find/delete/exit): ").lower()

        if command == "add":
            name = input("Ім'я: ")
            phone = input("Телефон: ")

            record = book.find(name)
            if record is None:
                record = Record(Name(name))
                book.add_record(record)

            record.add_phone(Phone(phone))
            print("Запис оновлено!")

        elif command == "show":
            if len(book.data) == 0:
                print("Адресна книга порожня.")
            else:
                print(book)

        elif command == "find":
            name = input("Ім'я: ")
            record = book.find(name)
            if record:
                print(record)
            else:
                print("Контакт не знайдено.")

        elif command == "delete":
            name = input("Ім'я: ")
            book.delete(name)
            print("Контакт видалено.")

        elif command == "exit":
            save_data(book)
            print("Дані збережено. До зустрічі!")
            break

        else:
            print("Невідома команда.")


if __name__ == "__main__":
    main()