class Rectangle:
    def area(self,l,b):
        return l * b
    def perimeter(self,l,b):
        return 2 * (l + b)

l = float(input("Enter length: "))
b = float(input("Enter breadth: "))
rect = Rectangle()
print(f"Area: {rect.area(l,b)}")
print(f"Perimeter: {rect.perimeter(l,b)}")
