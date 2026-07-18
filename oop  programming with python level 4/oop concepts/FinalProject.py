class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print(f"Name: {self.name}, Age: {self.age}" )
class student(person):
    school_name = "ABC High School"
    def __init__(self, name, age, roll, marks,class_name):
        super().__init__(name, age)
        self.roll = roll
        self.__marks = marks
        self.class_name = class_name
    def set_marks(self, marks):
        self.__marks = marks
    def get_marks(self):
        return self.__marks
    def grade(self):
        if self.__marks >= 90:
            return 'A'
        elif self.__marks >= 80:
            return 'B'
        elif self.__marks >= 70:
            return 'C'
        elif self.__marks >= 60:
            return 'D'
        else:
            return 'F'
    def show_info(self):
        super().show_info()
        print(f"Roll: {self.roll}, Class: {self.class_name}, Marks: {self.__marks}, Grade: {self.grade()}")
    def __del__(self):
        print(f"Student {self.name} with roll {self.roll} is being deleted.")
    
class teacher(person):
    def __init__(self, name, age,subject):
        super().__init__(name, age)
        self.subject = subject

    def show_info(self):
        super().show_info()
        print(f"Subject: {self.subject}")

class admin(teacher):
    def __init__(self, name, age, subject, password):
        super().__init__(name, age, subject)
        self.password = password

    def add_student(self, student_list, student):
        student_list.append(student)
        print(f"Student {student.name} added.")

    def remove_student(self, student_list, roll,class_name):
        for student in student_list:
            if student.roll == roll and student.class_name==class_name:
                student_list.remove(student)
                print(f"Student {student.name} removed.")
                return
            print(f"No student found with roll {roll} in class {class_name}.")

    def update_marks(self, student_list,roll,class_name,new_marks):
        for student in student_list:
            if student.roll == roll and student.class_name == class_name:
                student.set_marks(new_marks)
                print(f"Marks for {student.name} updated to {new_marks}.")
                return
        print(f"No student found with roll {roll} in class {class_name}.")


student_list = []
admin1 = admin("Jack",45,"ICT","jack123")

while True:
    
    name = input("Enter admin name:").capitalize()
    passkey = input("Enter admin password:")

    if name == admin1.name and passkey == admin1.password:
        print("Login Successful")
        break

    else:
        print("Invalid input!!!")
while True:

    print("1.Add student")
    print("2.Remove student")
    print("3.Update student marks")
    print("4.Exit")

    option=input(("Enter your option(the corresponding number):"))


    if option == "1":

        name = input("Enter name of student:")
        age = int(input("Enter your roll number:"))
        clas = int(input("Enter your class:"))
        roll = input("Enter your roll:")
        marks = int(input("Enter student marks:"))

        student = student(name,age,roll,marks,clas)
        admin1.add_student(student_list,student)

