class employee:
    def __init__(self,name,emp_id):
        self.name = name
        self.emp_id = emp_id

    def show_values(self):
        print(f"""

Name : {self.name}

Employee ID : {self.emp_id}



""")
        


class full_time_employee(employee):

    def __init__(self,name,emp_id,monthly_salary):

        self.monthly_salary = monthly_salary


        super().__init__(name,emp_id)

    def calculate_salary(self):

        return self.monthly_salary+(self.monthly_salary*20/100)
    

    def show_values(self):

        print(f"""

Name : {self.name}

Employee ID : {self.emp_id}


Final_salary:{self.calculate_salary()}


""")
        

class part_time_employee(employee):

    def __init__(self,name,emp_id,hourly_rate,hourly_worked):

        self.hourly_rate = hourly_rate

        self.hourly_worked = hourly_worked

        super().__init__(name,emp_id)
      

    def calculate_salary(self):

        return self.hourly_rate*self.hourly_worked
        
    def show_values(self):

        print(f"""

Name : {self.name}

Employee ID : {self.emp_id}


Final_salary:{self.calculate_salary()}


""")


inp = input("Enter your employee category:").lower().strip()


if inp == 'full time':

    salary = int(input("What is your monthly salary:"))

elif inp == 'part time':

    hour = int(input("Enter your working hours:"))

    


if inp == 'full time':

    

    full = full_time_employee("Shaan","8093284",salary)

    full.show_values()

elif inp == 'part time':

    

    part = part_time_employee("Shaan","8093284",40,hour)

    part.show_values()






