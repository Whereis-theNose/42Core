import random

def gen_player_achievements(player, achievements, wts):
    player = random.choices(achievements, weights = wts, k = 20)
    return (set(player))
    

if __name__ == "__main__":
    common_achievements = ["Green Guardian",
    "Harvest Hero",
    "Photosynthesis Master",
    ]
    
    rare_achievements = ["Seed Summoner",
    "Soil Sage",
    "Eco Warrior",
    "Carbon Slayer",
    "Pollinator's Champion",
    "Vermicompost Virtuoso",
    "Water Sentinel",
    "Biodiversity Beacon",
    "Permaculture Prophet",
    "Invasive Annihilator",
    "Native Nomad",
    "Composting Crusader",
    "Greenhouse Guardian",
    "Herb Artificer",
    "Mycology Mystic",
    "Orchid Oracle",
    "Zen Gardener",
    "Artisan Gardener",
    "Bee Keeper's Bond",
    "Climate Counterforce",
    "Decomposition Diviner",
    "Ecosystem Engineer",
    ]

    achievements = common_achievements + rare_achievements
    print("\n   === Achievement Tracker System ===")
    Judy = set()
    Cody = set()
    Lasgo = set()
    Nora = set()
    wts = [20] * 3 + [1] * 22
    Judy = gen_player_achievements(Judy, achievements, wts)
    Cody = gen_player_achievements(Cody, achievements, wts)
    Lasgo = gen_player_achievements(Lasgo, achievements, wts)
    Nora = gen_player_achievements(Nora, achievements, wts)
    print(f"\nPlayer Judy: {Judy}")
    print(f"\nPlayer Cody: {Cody}")
    print(f"\nPlayer Lasgo: {Lasgo}")
    print(f"\nPlayer Nora: {Nora}")

    print("\n   === Achievements Among Players ===")
    fullset = Judy.union(Cody, Lasgo, Nora)
    print(f"{fullset}")

    print("\n   === Shared Triumphs ===")
    print(f"{Nora.intersection(Judy, Cody, Lasgo)}")

    print("\n   === Unique Feats ====")
    print(f"Judy: {Judy.difference(Cody, Lasgo, Nora)}")
    print(f"Cody: {Cody.difference(Judy, Nora, Lasgo)}")
    print(f"Lasgo: {Lasgo.difference(Nora, Judy, Cody)}")
    print(f"Nora: {Nora.difference(Judy, Cody, Lasgo)}")

    print("\n   === Upcoming Challenges ===")
    print(f"\nJudy: {set(achievements) - Judy}")
    print(f"\nCody: {set(achievements) - Cody}")
    print(f"\nLasgo: {set(achievements) - Lasgo}")
    print(f"\nNora: {set(achievements) - Nora}")