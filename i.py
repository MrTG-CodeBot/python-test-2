from mathpackage.calculation import sum, multiply, subtract, divide

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print(f"Sum: {sum(num1, num2)}")
print(f"Multiplication: {multiply(num1, num2)}")
print(f"Subtraction: {subtract(num1, num2)}")
print(f"Division: {divide(num1, num2)}")