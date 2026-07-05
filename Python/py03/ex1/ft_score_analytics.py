import sys

def mvp(somelist=list):
    biggest = somelist[0]
    i = 0

    for i in range(length):
        if somelist[i] > biggest:
            biggest = somelist[i]
    return biggest

def lvp(somelist=list):
    lowest = somelist[0]
    i = 0

    for i in range(length):
        if somelist[i] < lowest:
            lowest = somelist[i]
    return lowest

def checker(argc, somelist=list):
    i = 1
    for i in range(1, argc):
        try:    
            somelist.append(int(sys.argv[i]))
        except Exception as e:
            print(f"Invalid parameter: {sys.argv[i]}")
    return somelist

def total(newlist):
    final = 0
    for i in range(length):
        final += newlist[i]
    return final

if __name__ == "__main__":
    argc = len(sys.argv)
    newlist = []
    
    print("===/ Analyzing the scores provided \\===")
    checker(argc, newlist)
    length = len(newlist)
    if length > 0:
        print(f"\nProcessed input: {newlist}")
        print(f"\nTotal accepted player scores: {length}")
        print(f"Total score: {total(newlist)}")
        print(f"Average score: {total(newlist) / length}")
        print(f"MVP score: {mvp(newlist)}")
        dif = mvp(newlist) - lvp(newlist)
        print(f"Score range: {dif}")
    else:
        print("No input provided. Please enter the scores.")