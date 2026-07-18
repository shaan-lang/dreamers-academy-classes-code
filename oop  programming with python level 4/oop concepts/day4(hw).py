class employee:
    def __init__(self,name,emp_id):
        self.name = name
        self.emp_id = emp_id

    def show_values(self):
        print(f"Name:{self.name}")
        print(f"Employee_id:{self.emp_id}")

class FullTimeEmployee(employee):
    def __init__(self,name,emp_id,monthly_salary):
        super().__init__(name,emp_id)
        self.monthly_salary=monthly_salary

    def calculate_salary(self):

        return self.monthly_salary + (self.monthly_salary*20/100)
    
    def show_values(self):
        super().show_values()
        print(f"Final Salary:{self.calculate_salary()}")   
        
class PartTimeEmployee(employee):
    def __init__(self, name, emp_id,hourly_rate,hourly_worked):
        super().__init__(name, emp_id)
        self.hourly_rate =hourly_rate
        self.hourly_worked = hourly_worked

    def calculate_salary(self):
        return self.hourly_rate*self.hourly_worked
    
    def show_values(self):
        super().show_values()
        print(f"Final_salary:{self.calculate_salary()}")



employees =[]

hour_rate = 100


while True:
    print("\n1.Enter a new employee")
    print("2.Show all employees")
    print("3.Exit")

    option = int(input("Choose a option:"))

    if option == 1:
        type = input('''Select a type of employee
        Press 1 for part time
        Press 2 for full time\n''')
        
        name = input("Enter the name of employee:").capitalize()
        id = input("Enter employee ID:")

        if type == '1':

            hour = int(input("Enter your working duration in hour:"))

            emp = PartTimeEmployee(name,id,hour_rate,hour)

            employees.append(emp)

        elif type == '2':

            salary = int(input("Enter your monthly salary:"))

            emp = FullTimeEmployee(name,id,salary)

            employees.append(emp)

    elif option == 2:

        if not employees:
            print("No employees have been registered.")

        else:

            print("""Employee Details
                     ----------------- """)

            for emp in employees:
                emp.show_values()

                print("------------------------------------")


    elif option==3:
        print("Ending Program")
        break

    else:
        print("Invaild input")