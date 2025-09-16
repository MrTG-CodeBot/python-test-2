#exception sample 
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    c = a / b
    print(f"The result of {a} divided by {b} is {c}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
else:
    print("No exceptions occurred.")
finally:
    print("Program execution completed.")