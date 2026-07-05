import sys

if __name__ == "__main__":
    mydict = {}
    print("=== Inventory System Analysis ===")
    i = 1
    for i in range(1, len(sys.argv)):
        try:
            pair = tuple(sys.argv[i].split(":"))
            if len(pair) != 2:
                print(f"Error - invalid parameter {pair}: expected 'key:value' format")
                continue
            mydict[pair[0]] = int(pair[1])
        except ValueError as ve:
            print(f"Quantity error for '{pair[1]}': {ve}")
    num_equip = sum(mydict.values())
    print(f"Current inventory: {mydict}")
    print(f"Item present in your inventory: {list(mydict.keys())}")
    print(f"Total quantity of ALL your items: {num_equip}")
    for key in mydict:
        part = round((mydict[key] / num_equip) * 100, 1)
        print(f"Item {key} represents {part}% of your inventory")

    biggest = max(mydict.values())
    lowest = min(mydict.values())
    for key in mydict:
        if mydict[key] == biggest:
            print(f"Item most abundant: {key} with quantity {mydict[key]}")
            break

    for key in mydict:
        if mydict[key] == lowest:
            print(f"Item least abundant: {key} with quantity {mydict[key]}")
            break
    mydict.update({'ancient rune': 1, 'trinket': 3})
    print(f"Updated inventory: {mydict}")