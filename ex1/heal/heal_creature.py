from ex0.creature import Creature
from .heal_capability import HealCapability


class Sproutling(Creature, HealCapability):
    def __init__(self, name, type):
        super().__init__(name, type)

    def attack(self) -> None:
        print(f"{self.name} uses Vine Whip!")

    def heal(self):
        print(f"{self.name} heals itself for a small amount")


class Bloomelle(Creature, HealCapability):
    def __init__(self, name, type):
        super().__init__(name, type)

    def attack(self) -> None:
        print(f"{self.name} uses Petal Dance!")

    def heal(self):
        print(f"{self.name} heals itself and others for a large amount")
