# Question one & two
class laptop:
    model="Lenovo"
    ram="20GB"
    rom="500GB" 
def run (self):
    print("The laptop is running.")

# Question three
class laptop:
    def __init__(self, model, ram, rom):
        self.model=model
        self.ram=ram
        self.rom=rom
    def __str__(self):
        return f"Laptop(model={self.model}, RAM={self.ram}, ROM={self.rom})"
my_laptop=laptop("Lenovo", "20GB", "500GB")
print(my_laptop)

# Question Four
class Gadget:
    def __init__(self, model):
        self.model=model

class laptop(Gadget):
    pass
Laptop=laptop("Lenovo")
print(Laptop.model)


# Activity two
class car:
    def move(self):
        return "Drives"
    
class Plane:
    def move(self):
        return "Flies"
    
class Human:
    def move(self):
        return "Walks"
    
class Frog:
    def move(self):
        return "Hops"
for object in [car(), Plane(), Human(), Frog()]:
    print(object.move())