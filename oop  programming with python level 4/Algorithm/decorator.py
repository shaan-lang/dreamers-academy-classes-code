class Character:
    def description(self):
        return "Basic Character"
    
    def stats(self):
        print("Health:100")
        print("Attack-20")
        print("Speed-5")
class character_decorator:
    def __init__(self,character):
        self.character=character
    def description(self):
        return self.character.description()
    def stats(self):
        return self.character.stats()
    
class shield_decorator(character_decorator):
    def description(self):
        return self.character.description()+"Shield"
    def stats(self):
        return self.character.stats()
        print("+50 defense")

class power_decorator(character_decorator):
    def description(self):
        return self.character.description()+'Power'
    def stats(self):
        return self.character.stats()
        print("Attack Boost +15")

class speed_decorator(character_decorator):
    def description(self):
        return self.character.description()+"Speed"
    def stats(self):
        return self.character.stats()
        print("Speed Boost +5")



player1 = Character()

player1.description()

        

    
    