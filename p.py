#single inheritance
class Student:
    def getstudent(self,name,rollno):
        self.name = name
        self.rollno = rollno
    def displaystudent(self):
        print(f"Name: {self.name}")
        print(f"Roll No: {self.rollno}")

class Marks(Student):
    def getmarks(self,marks):
        self.marks = marks
    def displaymarks(self):
        print(f"Marks: {self.marks}")

m = Marks()
m.getstudent("Sora", 21)
m.getmarks(90)
m.displaystudent()
m.displaymarks()