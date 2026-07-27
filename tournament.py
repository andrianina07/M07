from ex2.battle_strategy import BattleStrategy, AggressiveStrategy, \
    NormalStrategy, DefensiveStrategy
from ex0.creature_factory import CreatureFactory, FlameFactory, AquaFactory
from ex1.heal import HealingCreatureFactory
from ex1.transform import TransformCreatureFactory


def tournament_printer(rank: int, opponents: list[tuple[CreatureFactory,
                                                  BattleStrategy]]) -> None:
    opponents_len = len(opponents)
    fight_type = ""
    if opponents_len > 2:
        fight_type = "multiple"
    elif opponents_len == 2:
        fight_type = "basic"
    print(f"Tournament {rank} ({fight_type})")
    print(" [ ", end="")
    for single in opponents:
        print(f"({single[0].create_base().name}", end="+")
        print(single[1].__class__.__name__.replace("Strategy", ""),
              end=")")
        print(",", end="")
    print(" ]")
    print("*** Tournament ***")
    print(f"{opponents_len} opponents involved\n")


def single_battle(opponents: list[tuple[CreatureFactory,
                                        BattleStrategy]]) -> None:
    for i in range(0, len(opponents) - 1):
        for j in range(i + 1, len(opponents)):
            print("* Battle *")
            creature1 = opponents[i][0].create_base()
            creature2 = opponents[j][0].create_base()
            print(f"{creature1.describe()}\n vs.\n{creature2.describe()}")
            print(" now fight!")
            try:
                opponents[i][1].act(creature1)
                opponents[j][1].act(creature2)
            except Exception as e:
                print(e)
            print()


if __name__ == "__main__":
    flameling = FlameFactory()
    sproutling = HealingCreatureFactory()
    aquahub = AquaFactory()
    shiftling = TransformCreatureFactory()
    normal = NormalStrategy()
    defense = DefensiveStrategy()
    aggressive = AggressiveStrategy()
    first_basic_battle = [(flameling, normal),
                          (sproutling, defense)]
    second_basic_battle = [(flameling, aggressive),
                           (sproutling, defense)]
    multiple_battle = [(aquahub, normal),
                       (sproutling, defense),
                       (shiftling, aggressive)]
    all_battle = [first_basic_battle, second_basic_battle, multiple_battle]
    for i in range(0, len(all_battle)):
        tournament_printer(i, all_battle[i])
        single_battle(all_battle[i])
