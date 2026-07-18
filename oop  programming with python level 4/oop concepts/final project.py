class family:
    def __init__(self,name,father,mother,child):
        self.name = name
        self.father = father
        self.mother = mother
        self.child = child

    def show_details(self):
        print(f'Family Name:{self.name}')
        print(f'Father:{self.father}')
        print(f'Mother:{self.mother}')
        print(f'Number of child:{self.child}')



society = []

while True:

    print("Family Management System\n")
    print("1.Add family")
    print("2.Remove family")
    print('3.Show All Family')
    print('4.Exit\n\n')
    print('Note: We only take families with 4 members or less')
    choice = int(input("Enter your choice:"))

    if choice == 1:
        name = input("Enter the name of the family:").lower()
        father = input("Enter the name of father/head of the family:")
        mother = input("Enter the name of mother of the family:")
        child = int(input("Enter the amount of child:"))

        fam = family(name,father,mother,child)
        society.append(fam)
        print("The family has beeen successfully created")

    elif choice == 2:
        name = input("Enter the name of the family:").lower()

        family_found = False
        for fam in society:
            
            if fam.name == name:
                family_found = True
                society.remove(fam)
                print("The family has been successfully removed")
                break
        if not family_found:
            print('Family not found')


    elif choice == 3:
        print("Details of All family\n\n\n")
        print("_________________________________________")

        for fam in society:
            fam.show_details()
            print("_________________________________________")


    elif choice == 4:
        print("Program ended successfully")
        break

    else:
        print("Invalid choice")









        
        