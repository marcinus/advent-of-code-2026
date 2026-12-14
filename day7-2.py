import sympy as sp
from sympy.solvers.solveset import linsolve

def solveLinearEquationSystem(searchFor, coords, between, relative):
    xEquations = []
    yEquations = []
    sX, sY = sp.symbols(f'{searchFor}_X, {searchFor}_Y')
    for name, x, y in coords:
        nameX, nameY = sp.symbols(f'{name}_X, {name}_Y')
        xEquations.append(nameX - x)
        yEquations.append(nameY - y)
    for name, a, b in between:
        nameX, nameY, aX, aY, bX, bY = sp.symbols(f'{name}_X, {name}_Y, {a}_X, {a}_Y, {b}_X, {b}_Y')
        xEquations.append(aX + bX - nameX * 2)
        yEquations.append(aY + bY - nameY * 2)
    for name, x, y, other in relative:
        nameX, nameY, otherX, otherY = sp.symbols(f'{name}_X, {name}_Y, {other}_X, {other}_Y')
        xEquations.append(nameX - otherX - x)
        yEquations.append(nameY - otherY - y)    
    xVars = list(set().union(*(e.free_symbols for e in xEquations)))
    yVars = list(set().union(*(e.free_symbols for e in yEquations)))
    xSol = next(iter(linsolve(xEquations, xVars)))
    ySol = next(iter(linsolve(yEquations, yVars)))
    return xSol[xVars.index(sX)], ySol[yVars.index(sY)]

def solve(input, searchFor='SHOVEL'):
    coords, between, relative = [], [], []
    for line in input.splitlines():
        if ' is at ' in line:
            name, position = line.split(' is at ')
            x, y = [int(c) for c in position.split(',')]
            coords.append((name, x, y))
        elif ' is between ' in line:
            name, others = line.split(' is between ')
            a, b = others.split(' and ')
            between.append((name, a, b))
        elif ' from ' in line:
            name, others = line.split(' is ')
            dxdy, other = others.split(' from ')
            dx, dy = [int(x) for x in dxdy.split(',')]
            relative.append((name, dx, dy, other))
        else:
            raise RuntimeException(f'Invalid format for {line}')

    return solveLinearEquationSystem(searchFor, coords, between, relative)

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

print(solve(open('day7.txt').read(), 'X'))
