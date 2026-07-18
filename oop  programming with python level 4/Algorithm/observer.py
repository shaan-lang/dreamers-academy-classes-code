class subscriber():
    def __init__(self,name):
        self.name = name

    def update(self,message):
        print(f'{self.name} received message:{message}')

class channel():
    def __init__(self,name):
        self.subscribers = []
        self.name = name

    def subscribe(self,subscriber):
        self.subscribers.append(subscriber)
        print(f'{subscriber.name} subscribed to {self.name}')

    def notify(self,message):
        print("Sending notifications")
        for i in self.subscribers:
            i.update(message)


alice = subscriber("Alice")
bob = subscriber("Bob")
john = subscriber('John')
emily = subscriber('Emily')

pythonchannel = channel("Python Tuts")
javachannel = channel("It's Java123")

pythonchannel.subscribe(alice)
pythonchannel.subscribe(emily)

javachannel.subscribe(emily)
javachannel.subscribe(bob)


pythonchannel.notify("New python tutorial")
javachannel.notify("New Java tutorial")