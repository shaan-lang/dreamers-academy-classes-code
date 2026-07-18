class Book:
    title = ''
    author = ''
    price = 0
    def __init__(self,t,a,p):

        self.title=t
        self.author=a
        self.price=p

    def show_details(self):
        print(f"""
TITLE : {self.title}
AUTHOR : {self.author}
PRICE : {self.price}

    


""")
    def apply_discount(self,discount):

        self.price =  ((100-discount)/100)*self.price

        return self.price

        
        
        


book1 = Book('The ALmanack By Naval Ravikant','Eric Jorgenson',100)
book2 = Book('The Atomic Habits','James Clear',500)
book3 = Book('Harry Potter','J.K. Rowling',700)  

book1.show_details()
book2.show_details()
book3.show_details()



discount_entry = int(input('Enter the discount in % of  books:'))


print(book1.apply_discount(discount_entry))
print(book2.apply_discount(discount_entry))
print(book3.apply_discount(discount_entry))