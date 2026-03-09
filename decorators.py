from functools import wraps
from typing import Callable


class PhoneValidationException(Exception):
    pass

class NameValidationException(Exception):
    pass

class BirthdayValidationException(Exception):
    pass

def input_error(func: Callable) -> Callable:
    @wraps(func)
    def inner(*args, **kwargs) -> str:
        try:
            return func(*args, **kwargs)

        except (NameValidationException, PhoneValidationException, BirthdayValidationException) as e:
            return str(e)
        
        except ValueError as e:
            # wrong number of args for add/change (unpacking error)
            if func.__name__ == "add_contact":
                return "Give me name and phone please."
            if func.__name__ == "add_birthday":
                return "Give me name and birth date please."
            if func.__name__ == "change_contact":
                return "Give me name, old and new phone numbers please."
            return "Enter the argument for the command"

        except IndexError as e:
            # missing name for phone command (args[0])
            if func.__name__ in ("show_phone", "show_birthday"):
                return "Enter user name."
            return "Enter the argument for the command."

        except KeyError:
            return "Contact not found"

        except Exception as e:
            return f"Unexpected error: {e}"

    return inner