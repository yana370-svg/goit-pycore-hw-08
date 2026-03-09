
from typing import Callable
from addressbook import AddressBook
from decorators import input_error
from record import Record

@input_error
def hello(args: list[str], book: AddressBook) -> str:
    return "How can I help you?"

@input_error
def add_contact(args: list[str], book: AddressBook) -> str:
    name, phone = args  # may raise ValueError
    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message

@input_error
def change_contact(args: list[str], book: AddressBook) -> str:
    if len(args) != 3:
        return "Invalid number of arguments. Usage: change [name] [old_number] [new_number]"
    name, old_number, new_phone = args
    record = book.find(name)
    if record is None:
        return "Contact does not exist, you can add it"
    else:
        record.edit_phone(old_number, new_phone)
        return "Phone changed"

@input_error
def show_phone(args: list[str], book: AddressBook) -> str:
    name = args[0] # IndexError
    record = book.find(name)
    if not record:
        raise KeyError
    return str(record)

@input_error
def show_all(args: list[str], book: AddressBook) -> str:
    if len(book.data) == 0:
        return "No contacts saved."
    return "\n".join([str(record) for record in book.data.values()])

@input_error
def show_birthday(args: list[str], book: AddressBook) -> str:
    name = args[0]          # IndexError
    record = book.find(name)
    if not record:
        raise KeyError
    if not record.birthday:
        return "Birthday not added to this contact."
    return record.birthday.value

@input_error
def add_birthday(args: list[str], book: AddressBook) -> str:
    name, birthday = args  # ValueError
    record = book.find(name)
    if not record:
        raise KeyError
    record.add_birthday(birthday)
    return "Birthday added."

@input_error
def birthdays(args: list[str], book: AddressBook) -> str:
    birthdays = book.get_upcoming_birthdays()
    if len(birthdays) == 0:
        return 'Upcoming birthdays not found.'
    
    return "\n".join([f"{item['name']}: {item['congratulation_date']}" for item in birthdays])

def build_handlers() -> dict[str, Callable[[list[str], dict[str, str]], str]]:
    return {
        "hello": hello,
        "add": add_contact,
        "change": change_contact,
        "phone": show_phone,
        "all": show_all,
        "add-birthday": add_birthday,
        "show-birthday": show_birthday,
        "birthdays": birthdays
    }