from abc import ABC, abstractmethod
from ex0 import Creature, CreatureFactory


class HealCapability(ABC):

    @abstractmethod
    def heal(self, target: Creature) -> str:
        pass


class TransformCapability(ABC):

    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Sproutling()

    def create_evolved(self) -> Creature:
        return Bloomelle()


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Sproutling", "Grass")

    def heal(self, target: Creature) -> str:
        if target == self:
            return f"{self.name} heals itself for a small amount of HP"
        return f"{self.name} heals {target} for a small amount of HP"

    def attack(self) -> str:
        return f"{self.name} uses Vine Whip!"


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Bloomelle", "Grass/Fairy")

    def heal(self, target: Creature) -> str:
        if target == self:
            message = f"{self.name} heals itself"\
                      f"and others for a large amount of HP"
            return message
        return f"{self.name} heals {target} and others for a large amount"

    def attack(self) -> str:
        return f"{self.name} uses Petal Dance!"


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Shiftling()

    def create_evolved(self) -> Creature:
        return Morphagon()


class Shiftling(Creature, TransformCapability):
    def __init__(self, transformed: bool = False) -> None:
        super().__init__("Shiftling", "Normal")
        self.form = transformed

    def attack(self) -> str:
        if self.form is True:
            return f"{self.name} performs a boosted strike!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        self.form = True
        return f"{self.name} shifts into a sharper form!"

    def revert(self) -> str:
        self.form = False
        return f"{self.name} returns to normal."


class Morphagon(Creature, TransformCapability):
    def __init__(self, transformed: bool = False) -> None:
        super().__init__("Morphagon", "Normal/Dragon")
        self.form = transformed

    def attack(self) -> str:
        if self.form is True:
            return f"{self.name} unleashes a devastating morph strike!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        self.form = True
        return f"{self.name} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self.form = False
        return f"{self.name} stabilizes its form."
