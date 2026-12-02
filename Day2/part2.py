

inputMap = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}
sortOrder = {
        'r': 1,
        'v': 2,
        'b': 3,
        'g': 4,
        'y': 5,
        'o': 6
}

def travelDistance(current, next):
    distance = (int(inputMap[next]) - int(inputMap[current]))
    if distance < 1:
        distance = distance + len(inputMap)
    return distance

start = 'r'
current = None
count = 0
sorted = []
reversed_codes = {value: key for key, value in sortOrder.items()}
with open('input.txt', 'r') as file:
    input = file.read()
    for letter in input.strip():
        sorted.append(sortOrder[letter])

    sorted.sort()
    for letter in sorted:
        if not current:
            current = start
        sortedLetter = reversed_codes[letter]
        previous = current
        current = sortedLetter
        distance = travelDistance(previous, current)
        count = count + distance

print(count)
