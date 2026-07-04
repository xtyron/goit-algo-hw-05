def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError: 
            return "Enter the argument for the command as well" # якщо юзер не вписав аргумент, то випаде цей стрінг
        except KeyError: 
            return "Contact not found"  # якщо контакт не є в словнику контактів то випаде цей стрінг
        except IndexError:
            return "Enter the argument for the command as well" # тут трошки не зрозумів де ця помилка може зіграти роль в коді на данному єтапі

    return inner

@input_error
def parse_input(user_input):            # парс функція для отримування аргументів та комманди
    cmd, *args = user_input.split()     # за домоги команди спліт даємо значенню змінной для комманди та аргументів
    cmd = cmd.strip().lower()           # нормування командорого стрінгу, щоб не треба було оброблювати різні ситуації (phone та Phone мають теж саме значення)
    return cmd, *args                   # повертаємо значення

@input_error
def add_contact(args, contacts):        # функція для додавання контакту
    name, phone = args                  # надаємо значення для змінних
    contacts[name] = phone              # додаємо ключ нєйм та його значченя номеру телефону в словник
    return "Contact added."

@input_error
def change_contact(args, contacts):     # функция для змінну номера телефону контакту
    name, phone = args                  # функція схожа на add_contact(args, contacts)
    if name in contacts:                # але в цьому лайні є перевірка, чи є ім*я в списку
        contacts[name] = phone          # ящко ім*я є, то змінюємо значення номеру в словнику
        return "Contact changed"        
    else:
        return "Contact not found"      # якщо ім*я не знайдено, то видаємо "контакт не знайдено" та не зміннюємо номер телефону
    
@input_error
def show_phone(args, contacts):         # функція для показу телефону
    name = args[0]                      # надаємо значення нєйм з аргументу
    if name in contacts:                # перевіряємо чи є нєйм в словнику
        return contacts[name]           # якщо ім*я є, то тоді повертаємо телефон
    else:
        return "Contact not found"      # якщо ж ні, то повертаємо що контакт не знайдено

@input_error
def show_all(contacts):                 # функція показу всіх контактів
    result = ""                         # для початку стрінг з результатом пустий
    for name, phone in contacts.items():            # але в цьому ціклі додається ім*я та телефон в стрінг
        result += f"{name} {phone}\n"               # додаємо змінні в стрінг
    return result                                   # повертаємо результат

def main():
    
    contacts = {}                                   # словник для контакту

    print("Welcome to the assistant bot!")          # дефолтний велком стрінг
    while True:
        user_input = input("Enter a command: ")     # інпут юзера
        command, *args = parse_input(user_input)    # надання інформації в змінні за допомогою фунції парс

        if command in ["close", "exit"]:            # команди для закриття боту
            print("Good bye!")
            break                                   # вихід з нескінченного циклу
        elif command == "hello":                     
            print("How can I help you?")            # команда хеллоу
        elif command == "add":                      
            print(add_contact(args, contacts))      # команда адд додає ім*я та телефон до словнику contacts
        elif command == "change":                   # команда чендж змінює телефон
            print(change_contact(args, contacts))     
        elif command == "phone":                    # команда для показу телефону в залежності від ім*я               
            print(show_phone(args, contacts))       
        elif command == "all":                      # команда для виведення всієї інформації     
            print(show_all(contacts))                
        else:
            print("Invalid command.")               # дефолтний вивід при невірному вводі команди

if __name__ == "__main__":
    main()