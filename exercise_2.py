from typing import Callable
import re


def generator_numbers(text: str):                               # функція генератору
    pattern = r'(?<= )(?\d+(?:\.\d+)?)(?= )'                # паттерн пошуку числа  (не зрозумів де на курсі повинен був навчитися регулярним виразам, тож працював з ГПТ)
    for match in re.findall(pattern, text):
        yield float(match)                                       # якщо перевірка успішна, то кидаємо це число в форматі флоут щоб уникнути можливих помилок

def sum_profit(text: str, func: Callable):                          # функція суми профіту
    total = 0                   
    for number in func(text):                                       # для кожного значення, що повертає генератор
        total += number                                             # додаємо це значення до результату
    return total                                                    # повертаємо результат

text =  " 5.5  12  12  12 12 вавава вава 2 ив2"

print(sum_profit(text, generator_numbers))