class LitEnergy:
    def __init__(self):
        self.sugar = ""
        self.coffein = ""
        self.water = ""
    
    def __str__(self):
        return f"LitEnergy: Cостав:{self.sugar}, {self.coffein}, {self.water}"

class Zavod_LitEnergy:
    def __init__(self):
        self.litenergy = LitEnergy()
    
    def set_sugar(self, sugar):  
        self.litenergy.sugar = sugar
        return self
    
    def set_coffein(self, coffein): 
        self.litenergy.coffein = coffein
        return self
    
    def set_water(self, water):  
        self.litenergy.water = water
        return self
    
    def build(self):  
        return self.litenergy

Zavod = (Zavod_LitEnergy()
    .set_sugar("сахар")
    .set_coffein("коффеин")
    .set_water("вода")
    .build()) 

print(Zavod) 