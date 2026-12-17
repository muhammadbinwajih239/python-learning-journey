# Python OOP Fundamentals

# Creating a Class
class Student:

    # Constructor
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    # Method
    def display_info(self):
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)

    # Another Method
    def introduce(self):
        print(f"My name is {self.name} and I am learning {self.course}.")


# Creating Objects
student1 = Student("Muhammad", 17, "AI and Data Science")
student2 = Student("Ali", 18, "Computer Science")


# Calling Methods
print("Student 1 Details:")
student1.display_info()
student1.introduce()

print("\nStudent 2 Details:")
student2.display_info()
student2.introduce()
