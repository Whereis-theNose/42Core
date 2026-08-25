from ex1 import (HealingCreatureFactory, TransformCreatureFactory,
                 HealCapability, TransformCapability)

if __name__ == "__main__":
    heal_fact = HealingCreatureFactory()
    trans_fact = TransformCreatureFactory()

    print("Testing Creature with healing capability\n base:")

    sprout = heal_fact.create_base()
    print(sprout.describe())
    print(sprout.attack())
    if isinstance(sprout, HealCapability):
        print(sprout.heal(sprout))

    print(" evolved:")

    bloom = heal_fact.create_evolved()
    print(bloom.describe())
    print(bloom.attack())
    if isinstance(bloom, HealCapability):
        print(bloom.heal(bloom))

    print("\nTesting Creature with transform capability\n base:")

    shift = trans_fact.create_base()
    print(shift.describe())
    print(shift.attack())
    if isinstance(shift, TransformCapability):
        print(shift.transform())
        print(shift.attack())
        print(shift.revert())

    print(" evolved:")

    morph = trans_fact.create_evolved()
    print(morph.describe())
    print(morph.attack())
    if isinstance(morph, TransformCapability):
        print(morph.transform())
        print(morph.attack())
        print(morph.revert())
