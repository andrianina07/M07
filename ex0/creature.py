from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self.name = name
        self.type = type
        super().__init__()

    @abstractmethod
    def attack(self) -> None:
        pass

    def describe(self) -> str:
        return (f"{self.name} is a {self.type} type Creature")


class Flameling(Creature):
    def __init__(self, name, type):
        super().__init__(name, type)

    def attack(self) -> None:
        print("Flameling uses Ember!")


class Pyrodon(Creature):
    def __init__(self, name: str, type: str) -> None:
        super().__init__(name, type)

    def attack(self) -> None:
        print("Pyrodon uses Flamethrower!")


class Aquabub(Creature):
    def __init__(self, name: str, type: str) -> None:
        super().__init__(name, type)

    def attack(self) -> None:
        print("Aquabub uses Water Gun!")


class Torrago(Creature):
    def __init__(self, name: str, type: str) -> None:
        super().__init__(name, type)

    def attack(self) -> None:
        print("Torragon uses Hydro Pump!")
