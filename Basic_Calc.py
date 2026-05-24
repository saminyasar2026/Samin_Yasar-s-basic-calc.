print("Welcome to Samin_Yasar's era")
class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


calc = Calculator()

print("=== Samin_Yasar's_CALCULATOR ===")

while True:

    print("\n1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "5":
        print("Calculator Closed")
        break

    num1 = float(input("First number: "))
    num2 = float(input("Second number: "))

    if choice == "1":
        print("Result:", calc.add(num1, num2))

    elif choice == "2":
        print("Result:", calc.subtract(num1, num2))

    elif choice == "3":
        print("Result:", calc.multiply(num1, num2))

    elif choice == "4":
        print("Result:", calc.divide(num1, num2))

    else:
        print("Invalid choice")