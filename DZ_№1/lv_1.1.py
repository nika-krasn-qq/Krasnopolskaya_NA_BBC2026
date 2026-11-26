import math

a = float(input())
o = input()

if o == "sqrt":
    print(math.sqrt(a))
elif o == "sin":
    print(math.sin(a))
elif o == "cos":
    print(math.cos(a))
else:
    b = float(input())
    if o == "+": print(a + b)
    elif o == "-": print(a - b)
    elif o == "*": print(a * b)
    elif o == "/": print(a / b if b != 0 else "ошибка! на ноль делить нельзя.")
    elif o == "^": print(a ** b)
