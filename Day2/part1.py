

inputMap = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}

def travelDistance(current, next):
    distance = (int(inputMap[next]) - int(inputMap[current]))
    if distance < 1:
        distance = distance + len(inputMap)
    return distance

start = 'r'
current = None
count = 0
with open('input.txt', 'r') as file:
    input = file.read()
    for letter in input.strip():
        if not current:
            current = start
        previous = current
        current = letter
        distance = travelDistance(previous, current)
        count = count + distance

print(count)
