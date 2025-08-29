# Base class
class GameCharacter:
    def __init__(self, name, health, power):
        self.name = name
        self.health = health
        self.power = power

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Power: {self.power}")

    def attack(self):
        print(f"{self.name} attacks with power {self.power}!")

# Subclass with inheritance and polymorphism
class Superhero(GameCharacter):
    def __init__(self, name, health, power, superpower):
        super().__init__(name, health, power)  # Calling the base class constructor
        self.superpower = superpower

    def display_info(self):
        super().display_info()
        print(f"Superpower: {self.superpower}")

    def attack(self):
        print(f"{self.name} uses their superpower: {self.superpower}")

# Creating objects
char1 = GameCharacter("Warrior", 100, 15)
hero1 = Superhero("Thunderbolt", 120, 25, "Lightning Strike")

char1.display_info()
char1.attack()

print()

hero1.display_info()
hero1.attack()

print()

#Activity 2: Polymorphism

class Vehicle:
    def move(self):
        print("The vehicle is moving.")

class Car(Vehicle):
    def move(self):
        print("Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("Sailing on the water")

# Demonstrating polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
