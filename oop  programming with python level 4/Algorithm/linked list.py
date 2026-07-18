class node:
    def __init__(self,data):
        self.data = data
        self.next=None

class linkedList:
    def __init__(self):
        self.head=None

    def insert_at_start(self,data):
        new_node = node(data)
        new_node.next = self.head
        self.head=new_node

    def printlist(self):
        temp=self.head
        while temp:
            print(temp.data,end='->')
            temp=temp.next

    def count(self):
        temp=self.head
        count = 0

        while temp:
            count +=1
            temp=temp.next

        return count
    
    def delete(self,value)

a=linkedList()

a.insert_at_start(30)
a.insert_at_start(20)
a.insert_at_start(10)

print(a.count())



