# Find first n prime numbers

n = int(input("Enter a number: "))
num = 2
primes = []
while len(primes) < n:
    is_prime = True
    if num<2:
        is_prime= False
    else:
        for i in range(2,int(num**0.5)+1):
            if num%i==0:
                is_prime =False
                break
    if is_prime:
        primes.append(num)
    num+=1
print(primes)