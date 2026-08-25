from ex0 import FlameFactory, AquaFactory, CreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()

    print("\nTesting Factory")
    print(base.describe())
    print(base.attack())

    print(evolved.describe())
    print(evolved.attack())


def test_battle(
        factory_1: CreatureFactory,
        factory_2: CreatureFactory
        ) -> None:
    first = factory_1.create_base()
    second = factory_2.create_base()

    print("\nTesting Battle")
    print(f"{first.describe()}")
    print("vs.")
    print(f"{second.describe()}")
    print("fight!")
    print(f"{first.attack()}")
    print(f"{second.attack()}")


if __name__ == "__main__":

    f_fact = FlameFactory()
    a_fact = AquaFactory()

    test_factory(f_fact)
    test_factory(a_fact)
    test_battle(f_fact, a_fact)
