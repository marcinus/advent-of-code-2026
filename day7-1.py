def recursivelySolveWithMemo(name, coords, between, relative, memo):
    if name in memo:
        return memo[name]
    if name in coords:
        return coords[name]
    if name in relative:
        dx, dy, other = relative[name]
        otherCoords = recursivelySolveWithMemo(other, coords, between, relative, memo)
        memo[name] = (otherCoords[0] + dx, otherCoords[1] + dy)
        return memo[name]
    if name in between:
        a, b = between[name]
        aCoords = recursivelySolveWithMemo(a, coords, between, relative, memo)
        bCoords = recursivelySolveWithMemo(b, coords, between, relative, memo)
        memo[name] = ((aCoords[0] + bCoords[0]) / 2, (aCoords[1] + bCoords[1]) / 2)
        return memo[name]
    raise RuntimeException(f'Invalid name for {name}')

def solve(input):
    coords, between, relative = dict(), dict(), dict()
    for line in input.splitlines():
        if ' is at ' in line:
            name, position = line.split(' is at ')
            x, y = [int(c) for c in position.split(',')]
            coords[name] = (x, y)
        elif ' is between ' in line:
            name, others = line.split(' is between ')
            a, b = others.split(' and ')
            between[name] = (a, b)
        elif ' from ' in line:
            name, others = line.split(' is ')
            dxdy, other = others.split(' from ')
            dx, dy = [int(x) for x in dxdy.split(',')]
            relative[name] = (dx, dy, other)
        else:
            raise RuntimeException(f'Invalid format for {line}')

    return recursivelySolveWithMemo('SHOVEL', coords, between, relative, dict())

sampleInput = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

print(solve(sampleInput))

print(solve(open('day7.txt').read()))
