from abc import ABC, abstractmethod


class TransformCapability(ABC):
    def __init__(self) -> None:
        self.transformed: bool = False

    @abstractmethod
    def transform(self) -> None:
        self.transformed = True
        print("")

    @abstractmethod
    def revert(self) -> None:
        self.transformed = False
