# multilevel inheritance
class Student:
    def getstudent(self, name, rollno):
        self.name = name
        self.rollno = rollno
    def dsiplaystudent(self):
        print(f"Name: {self.name}")
        print(f"Roll No: {self.rollno}")
class Marks(Student):
    def getmarks(self, marks):
        self.marks = marks
    def displaymarks(self):
        print(f"Marks: {self.marks}")
class Result(Marks):
    def displayresult(self):
        print(f"Grade: {self.marks}")
        print(f"Result: {self.marks >= 40 and 'pass' or 'fail'}")

r = Result()
r.getstudent("Sora", 21)
r.getmarks(90)
r.dsiplaystudent()
r.displaymarks()
r.displayresult()