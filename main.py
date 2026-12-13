import os


def distance(rows):
    stride = len(rows[0]) + 1
    grid = b'#'.join(rows)
    front = 1 << grid.index(b'S')
    back = 1 << grid.index(b'E')
    unused = int(grid.translate(BITS)[::-1], 2) ^ front ^ back
    steps = 0
    while front and back:
        # Reconsider direction every eight layers. Each expansion still
        # completes one BFS layer, regardless of the direction chosen.
        if steps & 7 == 0 and front.bit_count() > back.bit_count():
            front, back = back, front
        neighbors = front << 1 | front >> 1 | front << stride | front >> stride
        steps += 1
        if neighbors & back:
            return steps
        front = neighbors & unused
        unused ^= front
    return -1


BITS = bytes.maketrans(b'#.SE', b'0111')


def solve(data):
    lines = iter(data.splitlines())
    answers = []
    for _ in range(int(next(lines))):
        height, width = map(int, next(lines).split())
        answers.append(str(distance([next(lines) for _ in range(height)])))
    return '\n'.join(answers)


if __name__ == '__main__':
    for name in os.listdir('/input'):
        if name.endswith('.in'):
            with open('/input/' + name, 'rb') as source:
                answer = solve(source.read())
            with open('/output/' + name[:-3] + '.out', 'wb') as output:
                output.write(answer.encode())
