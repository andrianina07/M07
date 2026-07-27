from ex0 import FlameFactory, AquaFactory


def check_factory(obj: FlameFactory | AquaFactory):
    print("Testing factory")
    base = obj.create_base()
    print(f"{base.describe()}")
    print(base.attack())
    evolved = obj.create_evolved()
    print(evolved.describe())
    print(evolved.attack())


def creature_fight(obj1: FlameFactory, obj2: AquaFactory):
    print("Testing battle")
    flame = obj1.create_base()
    aqua = obj2.create_base()
    print(f"{flame.describe()}\n"
          " vs.\n"
          f"{aqua.describe()}\n"
          " fight!")
    print(flame.attack())
    print(aqua.attack())


if __name__ == "__main__":
    flame_factory: FlameFactory = FlameFactory()
    check_factory(flame_factory)
    print()
    aqua_factory: AquaFactory = AquaFactory()
    check_factory(aqua_factory)
    print()
    creature_fight(flame_factory, aqua_factory)
