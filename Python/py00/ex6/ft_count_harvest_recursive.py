def ft_harvest_recursive():
    helper()
    print("Harvest time!")

def helper(days = None):
    if days is None:
        days = int(input("Days until harvest: "))
    if days == 0:
        return
    helper(days - 1)
    print(f"Day {days}")