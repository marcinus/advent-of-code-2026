

def solve(input):
    seedLine, startLine, lengthLine = input.splitlines()
    _, seed = seedLine.split(': ')
    _, start = startLine.split(': ')
    _, length = lengthLine.split(': ')
    start, length = int(start), int(length)
    chars = list(seed)
    n = 1
    while len(chars) < start-1+length:
        for i in range(n):
            chars.append(chars[2*n-i-2])
        n += 1
    return ''.join(chars)[start-1:start-1+length]

sampleInput = """Seed: abcde
Password start: 60
Password length: 8
"""

print(solve(sampleInput))

print(solve(open('day8.txt').read()))
