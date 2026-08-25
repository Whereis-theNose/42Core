from ex0 import FlameFactory, AquaFactory, CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (NormalStrategy, AggresiveStrategy,
                 DefensiveStrategy, BattleStrategy)


fire = FlameFactory()
water = AquaFactory()
healer = HealingCreatureFactory()
trans = TransformCreatureFactory()

norm = NormalStrategy()
aggro = AggresiveStrategy()
defend = DefensiveStrategy()


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i, (factory_a, strategy_a) in enumerate(opponents):
        for j, (factory_b, strategy_b) in enumerate(opponents):
            if i >= j:
                continue

            creature_a = factory_a.create_base()
            creature_b = factory_b.create_base()

            print("\n* Battle *")
            print(creature_a.describe())
            print("     vs.")
            print(creature_b.describe())
            print("\n now fight!")

            try:
                print(strategy_a.act(creature_a))
                print(strategy_b.act(creature_b))
            except Exception as e:
                print(f"Battle error, aborting tournament: {e}")
                return


if __name__ == "__main__":
    # Tournament 0 (basic)
    opponents_0: list[tuple[CreatureFactory, BattleStrategy]] = [
        (fire, norm),
        (healer, defend),
    ]

    # Tournament 1 (error)
    opponents_1: list[tuple[CreatureFactory, BattleStrategy]] = [
        (fire, aggro),
        (healer, defend),
    ]

    # Tournament 2 (multiple)
    opponents_2: list[tuple[CreatureFactory, BattleStrategy]] = [
        (water, norm),
        (healer, defend),
        (trans, aggro),
    ]

    print("Tournament 0 (basic)")
    battle(opponents_0)

    print("Tournament 1 (error)")
    battle(opponents_1)

    print("Tournament 2 (multiple)")
    battle(opponents_2)
