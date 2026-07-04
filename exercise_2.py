from typing import Callable


def generator_numbers(text: str):               # функція генератору
    for item in text.split():                   # цикл фор для повернення чисел в стрігну (для кожної "штуки" в стрінгу)
        if item.isdigit() or item.replace(".", "").isdigit():       # перевірка чи є ця штука числом, тербя змінювати крапку на пробіл щоб перевіряти числа с крапкой. Функція isdigit() повератає False з числом з крапкою
            yield float(item)                                       # якщо перевірка успішна, то кидаємо це число в форматі флоут щоб уникнути можливих помилок

def sum_profit(text: str, func: Callable):                          # функція суми профіту
    total = 0                   
    for number in func(text):                                       # для кожного значення, що повертає генератор
        total += number                                             # додаємо це значення до результату
    return total                                                    # повертаємо результат

text =  "Загальний дохід працівника складається з декількох частин: 1000.21 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."

print(sum_profit(text, generator_numbers))