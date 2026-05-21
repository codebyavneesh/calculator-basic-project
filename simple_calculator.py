# Simple Calculator in Python

print("=== Simple Calculator ===")

# User se numbers input lo
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Operator input
print("\nChoose Operation")
print("+  Addition")
print("-  Subtraction")
print("*  Multiplication")
print("/  Division")

choice = input("Enter operator (+, -, *, /): ")

# Operations
if choice == "+":
    result = num1 + num2
    print("Result =", result)

elif choice == "-":
    result = num1 - num2
    print("Result =", result)

elif choice == "*":
    result = num1 * num2
    print("Result =", result)

elif choice == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result =", result)
    else:
        print("Error! Division by zero is not allowed.")

else:
    print("Invalid Operator!")