# Bubble Sort

n = list(map(int, input("Ennter the elements: ").split()))
print(f"Unsorted list: {n}")

for i in range(len(n)):
    for j in range(len(n)-i-1):
        if n[j]>n[j+1]:
            n[j],n[j+1]=n[j+1],n[j]
print(f"Sorted list: {n}")
