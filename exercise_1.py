def caching_fibonacci():        # зовнішня функція
    cache = {}                  # словник для зберігання інформації
    def fibonachi(n):           # внутрішня фукція
        if n <= 0:              # щоб уникнути зайві розрахування прописуємо умови для чисел <= 0
            return 0
        if n == 1:              # щоб уникнути зайві розрахування прописуємо умови для 1
            return 1
        if n in cache:          # щоб уникнути зайві розрахування, перевіряємо чи є число вже в словнику
            return cache[n]
        
        cache[n] = fibonachi(n - 1) + fibonachi(n - 2)      # розрахунок числа (основна логіка)
        return cache[n]                                     # повертаємо словник
    return fibonachi                                        # замикаємо фукнцію

fib = caching_fibonacci()

print(fib(10))
print(fib(15))
print(fib(67))