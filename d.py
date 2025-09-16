# Linear Search

elements = list(map(int, input("Enter the number: ").split()))

target = int(input("Enter the target: "))

for i in range(len(elements)):
    if elements[i] == target:
        is_found = True
        print(f"Element found at index {i}")
        break
    else:
        is_found = False
if not is_found:
    print("Element not found")
else:
    print("Search complete")