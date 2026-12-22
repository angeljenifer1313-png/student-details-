class Student:

    def get_details(self):
        self.rollno = int(input("Enter Roll No: "))
        self.name = input("Enter Student Name: ")
        self.mark1 = int(input("Enter Tamil Mark: "))
        self.mark2 = int(input("Enter English Mark: "))
        self.mark3 = int(input("Enter Maths Mark: "))
        self.mark4 = int(input("Enter Science Mark: "))
        self.mark5 = int(input("Enter Social Mark: "))

    def calculate_total(self):
        self.total = self.mark1 + self.mark2 + self.mark3 + self.mark4 + self.mark5

    def calculate_average(self):
        self.average = self.total / 5

    def display(self):
        print(" Student Details ")
        print("Roll No:", self.rollno)
        print("Name:", self.name)
        print("Tamil:", self.mark1)
        print("English:", self.mark2)
        print("Maths:", self.mark3)
        print("Science:", self.mark4)
        print("Social:", self.mark5)
        print("Total:", self.total)
        print("Average:", self.average)


student1 = Student()

student1.get_details()
student1.calculate_total()
student1.calculate_average()
student1.display()
