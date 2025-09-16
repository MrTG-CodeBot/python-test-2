# sum of first n natural number

def natural_number(n):
    if n <= 1:
        return n
    return n + natural_number(n - 1)

n = int(input("Enter a number: "))
print(f"The sum of first {n} natural numbers is {natural_number(n)}")