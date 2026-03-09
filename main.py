from addressbook import AddressBook
from cmd_functions import build_handlers
from address_book_loader import save_data, load_data


def parse_input(user_input: str) -> tuple[str, list[str]]:    
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd, *args = parts
    return cmd.lower(), args


def main():
    book = load_data()
    handlers = build_handlers()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)
        if command in ["close", "exit"]:
            print("Good bye!")
            save_data(book)
            break
        
        handler = handlers.get(command)
        if handler is None:
            print("Invalid command.")
            continue
        
        result = handler(args, book)
        print(result)    
        
            
if __name__ == '__main__':
    main()