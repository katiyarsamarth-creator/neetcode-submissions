class Hero:
    def __init__(self, name: str, power: int):
        self.name = name
        self.health = 100
        self.power = power
    
    def attack(self) -> int:
        return self.power

class Warrior(Hero):
    def attack(self) -> int:
        power = self.power + 10
        return power

class Mage(Hero):
    def attack(self) -> int:
        power = self.power + 20
        self.health = 80
        return power  

def show_attack(hero: Hero):
    print(f"{hero.name} attacks with {hero.attack()} damage!")

# Do not modify the following code
warrior = Warrior("Bob", 20)
mage = Mage("Alice", 15)

show_attack(warrior)  
show_attack(mage)    
