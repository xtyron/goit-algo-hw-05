from typing import Callable
import re


def generator_numbers(text: str):                               # функція генератору
    pattern = r"\s\d+\.\d+\s|\s\d+\s"                           # паттерн пошуку числа пробіл число крапка числа пробіл або пробіл число пробіл
    for match in re.findall(pattern, text):
        yield float(match)                                       # якщо перевірка успішна, то кидаємо це число в форматі флоут щоб уникнути можливих помилок

def sum_profit(text: str, func: Callable):                          # функція суми профіту
    total = 0                   
    for number in func(text):                                       # для кожного значення, що повертає генератор
        total += number                                             # додаємо це значення до результату
    return total                                                    # повертаємо результат

text =  " 5.5 12f 123 пп12"

print(sum_profit(text, generator_numbers))