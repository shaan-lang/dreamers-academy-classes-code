class Student:
    def __init__(self, name, age, grade):
        self.__name = name      # Private attribute
        self.__grade = grade    # Private attribute
        self.__age = age        # Private attribute
    # Getter for name
    def get_name(self):
        return self.__name

    # Setter for name
    def set_name(self, name):
        self.__name = name

    # Getter for age
    def get_age(self):
        return self.__age

    # Setter for age
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Please enter a valid age.")

    # Getter for grade
    def get_grade(self):
        return self.__grade

    # Setter for grade
    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
        else:
            print("Please enter a valid grade between 0 and 100.")


obj = Student("Alice", 20, 85)
print(obj.get_name())      # Accessing private attribute via getter
obj.set_grade(90)          # Modifying private attribute via setter
