class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance

    def show_details(self):
        print(f"Name:{self.name}")
        print(f"Balance:{self.__balance}")

    def deposit(self,amount):
        return self.__balance + amount
        
    
    def withdraw(self,amount):
        return self.__balance - amount
    


bank_accounts = []

while True:
    print("1.Create Account")
    print("2.Deposit Money")
    print("3.Withdraw money")
    print("4.Show details")
    option = input("Enter your option:")

    if option == '1':
        name = input("Enter your name:")
        balance = int(input("Enter your balance:"))
        if balance >=1000:
            obj = BankAccount(name,balance)
            bank_accounts.append(obj)
        else:
            print("Enter atleast 1000 tk")

    elif option == '2':
        name = input("Enter bank account name:")
        amount = int(input("Enter your amount:"))
        if amount < 1000:
            
            print("Please deposit atleast 1000 TK.")

        else:

            account_found = False

            for obj in bank_accounts:
                if obj.name == name:
                    account_found=True
                    obj.deposit(amount)
                    print("The amount has been successfully deposited to the account.")
                    
                    break

            if not account_found:
                print("There is no account named this.")



        

    elif option == '3':
        name = input("Enter bank account name:")
        amount = int(input("Enter the amount:"))

        account_found = False
        for obj in bank_accounts:
            if obj.name == name:
                account_found=True
                if amount >= obj.__balance:
                    print("Invalid withdrawal amount.")

                else:
                    obj.withdraw(amount)
                    print("The amount has been withdrawed from the account.")

        if not account_found:
            print("No account has been created with the name.")





        

    elif option == "4":
        for obj in bank_accounts:
            print(obj.show_detalis())
            print("_________________")





    





    



    