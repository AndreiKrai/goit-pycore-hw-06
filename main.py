from collections import UserDict
from validation import validate_phone

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, value):
        super().__init__(value)
		

class Phone(Field):
    def __init__(self, value):
        validate_phone(value)
        super().__init__(value)

class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []
    
    def add_phone(self, phone: str):
        validate_phone(phone)
        if any(p.value == phone for p in self.phones):
            raise ValueError("This phone number already exists.")
        self.phones.append(Phone(phone))

    def edit_phone(self, phone_to_edit:str, new_phone:str) -> None:
        validate_phone(phone_to_edit)
        validate_phone(new_phone)
        for i, p in enumerate(self.phones):
            if p.value == phone_to_edit:
                self.phones[i] = Phone(new_phone)
                return
        raise ValueError(f"Phone number '{phone_to_edit}' not found.")


    def find_phone(self, phone_to_find:str) -> str | None:
        for p in self.phones:
            if p.value == phone_to_find:
                return p.value
        return None
    



    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record: 'Record'):
        self.data[record.name.value] = record

    def find(self, name:str) ->"Record | None":
        return self.data.get(name)
    
    def delete(self, name: str) -> None:
        if name in self.data:
            del self.data[name]
    

book = AddressBook()

    # Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону в записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

# Видалення запису Jane
book.delete("Jane")
