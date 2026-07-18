class Warrior():
    def attack(self):
        print('Warrior')
class Mage():
    def attack(self):
        print("Mage")
class Archer():
    def attack(self):
        print("Archer")


class character_selection():
    @staticmethod
    def select_character(name):
        if name== "Warrior":
            return Warrior()
        elif name == "Mage":
            return Mage()
        elif name == "Archer":
            return Archer()
        


player1 = character_selection.select_character('Warrior')
player1.attack()

