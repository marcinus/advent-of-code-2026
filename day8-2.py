import math

# This I have written myself
def generatedUpTo(s, n):
    return s + n * (n+1) // 2

def solve(input):
    seedLine, startLine, lengthLine = input.splitlines()
    _, seed = seedLine.split(': ')
    _, start = startLine.split(': ')
    _, length = lengthLine.split(': ')
    start, length = int(start) + 100000000000000, int(length)
    chars = list(seed)
    passw = []
    n = 1
    for k in range(start-1, start+length-1):
        while k >= len(seed):
            # This was written by AI
            d = k - len(seed)
            # I should have seen that the formula simplifies to the quadratic equation
            n = (math.isqrt(8 * d + 1) + 1) // 2
            # This I could have inferred
            offset = k - generatedUpTo(len(seed), n - 1)
            k = 2*n - offset - 2
        passw.append(seed[k])
    return ''.join(passw)

sampleInput = """Seed: abcde
Password start: 60
Password length: 8
"""

print(solve(sampleInput))

print(solve(open('day8.txt').read()))
