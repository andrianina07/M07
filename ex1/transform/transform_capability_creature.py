from ex0.creature import Creature
from .transform_capability import TransformCapability


class Shiftling(Creature, TransformCapability):
    def __init__(self, name, type):
        super().__init__(name, type)

    def transform(self):
        if not self.is_transformed:
            self.is_transformed = True
            print(f"{self.name} shifts into a sharper form!")

    def revert(self):
        if self.is_transformed:
            self.is_transformed = False
            print(f"{self.name} returns to normal.")

    def attack(self):
        if self.is_transformed:
            print(f"{self.name} performs a boosted strike!")
        else:
            print(f"{self.name} attacks normally.")


class Morphagon(Creature, TransformCapability):
    def __init__(self, name, type):
        super().__init__(name, type)

    def transform(self):
        if not self.is_transformed:
            self.is_transformed = True
            print(f"{self.name} morphs into a dragonic battle form!")

    def revert(self):
        if self.is_transformed:
            self.is_transformed = False
            print(f"{self.name} stabilizes its form.")

    def attack(self):
        if self.is_transformed:
            print(f"{self.name} unleashes a devastating morph strike!")
        else:
            print(f"{self.name} attacks normally.")
