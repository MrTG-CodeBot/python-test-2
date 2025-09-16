def findsum(n):
    sum = 0
    for i in str(n):
        sum += int(i)
    return sum

n = int(input("Enter a number: "))
print(f"The sum of digits in {n} is {findsum(n)}")