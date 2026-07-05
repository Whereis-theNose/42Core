import typing
import random

def gen_event(players, actions) -> typing.Generator[tuple, None, None]:
    pair = []
    pair.append(random.choice(players))
    pair.append(random.choice(actions))
    yield(pair)

def consume_event(dalist):
    pick = random.choice(dalist)
    dalist.remove(pick)
    yield(pick)

if __name__ == "__main__":
    
    players = ['John', 'Alice', 'Bob', 'Sarah', 'Mike', 'Emma', 'David', 'Lisa', 'Chris', 'Jessica', 'Daniel', 'Michelle', 'James', 'Amanda', 'Robert', 'Jennifer', 'William', 'Karen', 'Richard', 'Nancy']
    actions = ['moving', 'jumping', 'running', 'walking', 'sitting', 'dancing', 'sleeping', 'eating', 'drinking', 'reading', 'writing', 'coding', 'laughing', 'crying', 'singing', 'drawing', 'climbing', 'swimming', 'flying', 'fighting']
    dalist = []

    i = 0
    for i in range(1000):
        event = gen_event(players, actions)
        pair = next(event)
        print(f"Event {i}: Player {pair[0]} did action {pair[1]}")

    for _ in range(10):
        event = gen_event(players, actions)
        dalist.append(next(event))

    print(f"\nBuilt list of 10 events: {dalist}")

    for _ in range(10):
        pick = consume_event(dalist)
        to_remove = next(pick)
        print(f"\nGot event from list: {to_remove}")
        print(f"Remains in list: {dalist}")
