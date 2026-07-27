from ex1.heal import HealingCreatureFactory
from ex1.transform import TransformCreatureFactory


if __name__ == "__main__":
    healing = HealingCreatureFactory()
    print("Testing Creature with healing capability")
    sproutling = healing.create_base()
    print(" base:")
    print(f"{sproutling.describe()}\n"
          f"{sproutling.attack()}\n"
          f"{sproutling.heal()}")
    print(" evolved:")
    bloomelle = healing.create_evolved()
    print(f"{bloomelle.describe()}\n"
          f"{bloomelle.attack()}\n"
          f"{bloomelle.heal()}")
    print("\nTesting Creature with transform capability")
    transform = TransformCreatureFactory()
    shiftling = transform.create_base()
    print(" base:")
    print(f"{shiftling.describe()}\n"
          f"{shiftling.attack()}\n"
          f"{shiftling.transform()}\n"
          f"{shiftling.attack()}\n"
          f"{shiftling.revert()}")
    morphagon = transform.create_evolved()
    print(" evolved:")
    print(f"{morphagon.describe()}\n"
          f"{morphagon.attack()}\n"
          f"{morphagon.transform()}\n"
          f"{morphagon.attack()}\n"
          f"{morphagon.revert()}")
