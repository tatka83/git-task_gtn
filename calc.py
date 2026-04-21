# Автор: Татьяна Гомбожапова

import math

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b

def sqrt(x):
    return math.sqrt(x)


if __name__ == "__main__":
    print("Простой калькулятор запущен.")
    print(f"2 + 2 = {add(2, 2)}")
    print(f"10 + 8 = {subtract(10,8)}")
    print(f"5 * 7 = {multiply(5,7)}")
    print(f"Корень из числа 49 = {sqrt(49)}")
