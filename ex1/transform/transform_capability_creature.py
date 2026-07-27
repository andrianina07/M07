from ex0.creature import Creature
from .transform_capability import TransformCapability


class Shiftling(Creature, TransformCapability):
    def __init__(self, name: str, type: str):
        super().__init__(name, type)

    def transform(self) -> str:
        if not self.is_transformed:
            self.is_transformed = True
        return f"{self.name} shifts into a sharper form!"

    def revert(self) -> str:
        if self.is_transformed:
            self.is_transformed = False
        return f"{self.name} returns to normal."

    def attack(self) -> str:
        if self.is_transformed:
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."


class Morphagon(Creature, TransformCapability):
    def __init__(self, name: str, type: str) -> None:
        super().__init__(name, type)

    def transform(self) -> str:
        if not self.is_transformed:
            self.is_transformed = True
        return f"{self.name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        if self.is_transformed:
            self.is_transformed = False
        return f"{self.name} stabilizes its form."

    def attack(self) -> str:
        if self.is_transformed:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."
