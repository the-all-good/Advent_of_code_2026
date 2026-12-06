from pathlib import Path

match = '#'

def createMap():
    map = []
    with open(Path(__file__).parent / "input.txt", "r") as file:
        lines = file.readlines()

        for y, line in enumerate(lines):
            map.append([])
            for x, letter in enumerate(line):
                map[y].append(letter)

    return map

def iterateMap():
    result = 0
    for index, row in enumerate(map):
        result += iterateRow(row, index)
    return result

def iterateRow(row, index):
    hits = [i for i, x in enumerate(row) if x == match]
    count = 0
    for i, x in enumerate(hits):
        for y in hits[i + 1:]:
            count += findSquare(x, y, index)
    return count

def findSquare(x, y, row):
    diff = y - x
    if diff + row >= len(map) or diff + row < 0:
        return 0
    if map[row + diff][x] == match and map[row + diff][y] == match:
        print(f"Found square at ({x}, {row}), ({y}, {row}), ({x}, {row + diff}), ({y}, {row + diff})")
        return 1
    return 0

map = createMap()
result = iterateMap()
print(result)
