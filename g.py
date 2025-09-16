# Factorial of a number

def fact1(num):
    result = 1
    for i in range(2, num + 1):
        result *= i
    return result

def fact(num):
    if num==0 or num==1:
        return 1
    else:
        return num*fact(num-1)

n = int(input("Enter a number: "))
print(f"The factorial of {n} is {fact1(n)}")