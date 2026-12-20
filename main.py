def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b
def main():
    print("Простой калькулятор")
    print("Операции: +, -, *, /")
    try:
        num1 = float(input("Первое число: "))
        op = input("Операция (+, -, *, /): ").strip()
        num2 = float(input("Второе число: "))
    except ValueError:
        print("Ошибка: введите корректные числа")
        return
    if op == "+":
        result = add(num1, num2)
    elif op == "-":
        result = subtract(num1, num2)
    elif op == "*":
        result = multiply(num1, num2)
    elif op == "/":
        result = divide(num1, num2)
    else:
        print("Неизвестная операция")
        return
    print(f"Результат: {result}")
main()

n=int(input())
m=int(input())
print(m**n)