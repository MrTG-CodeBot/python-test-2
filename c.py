# Sum and Average of n numbers

n = list(map(int, input("Enter the number: ").split()))
sum = 0
for i in n:
    sum +=i
print("Sum:", sum)

print("Average:", sum/len(n))