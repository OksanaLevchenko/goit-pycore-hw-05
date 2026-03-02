def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter user name."
    return inner

@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error
def show_phone(args, contacts):
    name = args[0]
    return contacts[name]

@input_error
def show_all(args, contacts):
    if not contacts:
        return "No contacts."
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    return "\n".join(result)

def main():
    contacts = {}
    while True:
        command = input("Enter a command: ").strip().lower()

        if command in ["exit", "close"]:
            print("Good bye!")
            break

        parts = command.split()
        cmd = parts[0] if parts else ""
        args = parts[1:]

        if cmd == "add":
            print(add_contact(args, contacts))
        elif cmd == "phone":
            print(show_phone(args, contacts))
        elif cmd == "all":
            print(show_all(args, contacts))
        else:
            print("Unknown command.")

if __name__ == "__main__":
    main()