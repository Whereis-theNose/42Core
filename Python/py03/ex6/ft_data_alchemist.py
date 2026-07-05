import random

if __name__ == "__main__":
    
    players = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
    first = [name.capitalize() for name in players]
    second = [name for name in players if name[0].isupper()]
    score_dic = {name: random.randrange(1, 1000) for name in first}
    total = sum(score_dic.values())
    average = round(total / len(score_dic), 2)
    high_scores = {name: value for (name, value) in score_dic.items() if value > average}

    print("=== Game Data Alchemist ===")
    print(f"\nInitial list of players: {players}")
    print(f"New list with all names capitalized: {first}")
    print(f"New list of capitalized names only: {second}")

    print(f"\nScore dict: {score_dic}")
    print(f"Score average is {average}")
    print(f"High scores: {high_scores}")
