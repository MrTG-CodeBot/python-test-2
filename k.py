def common(a,b):
    return any(i in b for i in a)
a = [1,2,3,4,5]
b = [6,7,8,9]
print(common(a,b))