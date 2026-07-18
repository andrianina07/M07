from abc import ABC, abstractmethod
from ex0.creature import Creature
from ex1.transform.transform_capability import TransformCapability
from ex1.heal.heal_capability import HealCapability
from typing import cast


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature):
        if hasattr(creature, "attack"):
            return True
        return False

    def act(self, creature: Creature):
        creature.attack()


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature):
        return hasattr(creature, "transform")

    def act(self, creature: Creature):
        if not self.is_valid(creature):
            raise Exception("Battle error, aborting tournament: "
                            f"Invalid Creature '{creature.name}' "
                            "for this aggressive strategy")
        creature_casting: TransformCapability = cast(TransformCapability,
                                                     creature)
        creature.attack()
        creature_casting.transform()
        creature_casting.revert()


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature):
        return hasattr(creature, "heal")

    def act(self, creature: Creature):
        if not self.is_valid(creature):
            raise Exception("Battle error, aborting tournament: "
                            f"Invalid Creature '{creature.name}' "
                            "for this aggressive strategy")
        creature.attack()
        creature_cast: HealCapability = cast(HealCapability, creature)
        creature_cast.heal()
