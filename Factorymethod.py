class Weapon:
    def attack(self): pass

class Sword(Weapon):
    def attack(self): return "Удар мечом"

class Bow(Weapon):
    def attack(self): return "Выстрел из лука"

class WeaponFactory:
    def create_weapon(self, weapon_type):
        weapons = {
            "sword": Sword,
            "bow": Bow
        }
        return weapons[weapon_type]()

factory = WeaponFactory()
sword = factory.create_weapon("sword")
bow = factory.create_weapon("bow")
print(sword.attack())  
print(bow.attack())  