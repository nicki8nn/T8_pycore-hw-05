# 1. Декоратор для обробки помилок
def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (ValueError, IndexError):
            # Якщо аргументів замало для розпаковки або звернення до індексу
            return "Enter the argument for the command"
        except KeyError:
            return "Contact not found."
    return inner

# 2. Функція парсингу
def parse_input(user_input: str) -> tuple:
    parts = user_input.split()
    if len(parts) == 0:
        return "", []
    cmd = parts[0].strip().lower()
    args = parts[1:]
    return cmd, args

# 3. Обробники команд (Handlers)
@input_error
def add_contact(args, contacts):
    # Якщо args порожній або має 1 елемент -> ValueError
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error
def change_contact(args, contacts):
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Contact updated."

@input_error
def show_phone(args, contacts):
    # Якщо args порожній -> IndexError
    name = args[0]
    return contacts[name]

def show_all_contacts(contacts):
    if not contacts:
        return "Your contact list is empty."
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])

# 4. Головний цикл (Main)
def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all_contacts(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()