a = float(input("Первое число: "))
b = float(input("Второе число: "))
op = input("Действие (+ или -): ")

if op == "+":
    print("Ответ:", a + b)
elif op == "-":
    print("Ответ:", a - b)
else:
    print("Неизвестная операция")