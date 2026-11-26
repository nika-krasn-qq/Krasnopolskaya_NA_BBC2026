import math

class Calculator:
    def run(self):
        while True:
            s = input()
            if s == "stop":
                break

            a = float(s)
            o = input()

            if o == "sqrt":
                print(math.sqrt(a))
                continue
            elif o == "sin":
                print(math.sin(a))
                continue
            elif o == "cos":
                print(math.cos(a))
                continue

            b = float(input())

            if o == "+":
                print(a + b)
            elif o == "-":
                print(a - b)
            elif o == "*":
                print(a * b)
            elif o == "/":
                print(a / b if b != 0 else "ошибка! на ноль делить нельзя.")
            elif o == "^":
                print(a ** b)

Calculator().run()
