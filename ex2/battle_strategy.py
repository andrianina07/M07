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
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        if hasattr(creature, "attack"):
            return True
        return False

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return hasattr(creature, "transform")

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception("Battle error, aborting tournament: "
                            f"Invalid Creature '{creature.name}' "
                            "for this aggressive strategy")
        creature_casting: TransformCapability = cast(TransformCapability,
                                                     creature)
        print(f"{creature.attack()}\n"
              f"{creature_casting.transform()}\n"
              f"{creature_casting.revert()}")


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return hasattr(creature, "heal")

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception("Battle error, aborting tournament: "
                            f"Invalid Creature '{creature.name}' "
                            "for this aggressive strategy")
        creature_cast: HealCapability = cast(HealCapability, creature)
        print(f"{creature.attack()}\n"
              f"{creature_cast.heal()}")
