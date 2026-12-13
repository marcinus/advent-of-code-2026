from collections import defaultdict
import operator

def parse(input):
    edges = defaultdict(set)
    for line in input.splitlines():
        u, vs = line.split('-')
        u = int(u)
        vs = [int(v) for v in vs.split(',')]
        for v in vs:
            edges[v].add(u)
        edges[u] |= set(vs)
    return edges

def assignCoords(edges, u):
    coords = dict()
    coords[u] = (0, 0)
    v, w = edges[u]
    edges[v].remove(u)
    edges[w].remove(u)
    coords[v] = (coords[u][0], coords[u][1]+1)
    coords[w] = (coords[u][0]+1, coords[u][1])
    while True:
        while len(edges[v]) == 2: # means we do not hit the corner
            x, y = edges[v]
            edges[x].remove(v)
            edges[y].remove(v)
            if y in coords or (x not in coords and len(edges[x]) > len(edges[y])):
                x, y = y, x
            coords[y] = (coords[v][0]+1, coords[v][1])
            coords[x] = (coords[v][0], coords[v][1]+1)
            v = x
        if len(edges[v]) == 1: # assign bottom-edge neighbor before switching columns
            z = next(iter(edges[v]))
            edges[z].remove(v)
            coords[z] = (coords[v][0]+1, coords[v][1])
        if len(edges[w]) == 2:
            x, y = edges[w]
            if x not in coords:
                x, y = y, x # x is already in coords (down), y is unvisited (right)
            edges[x].remove(w)
            edges[y].remove(w)
            coords[y] = (coords[w][0]+1, coords[w][1])
            v, w = x, y
        else:
            assert len(coords) == len(edges)
            return coords
    
def minus(a, b):
    return tuple(map(operator.sub, a, b))
    
def plus(a, b):
    return tuple(map(operator.add, a, b))

def rotate90(coords):
    newCoords = dict()
    for k, (x, y) in coords.items():
        newCoords[k] = (-y, x)
    return newCoords
    
def symmetry(coords, n, m):
    newCoords = dict()
    for k, (x, y) in coords.items():
        newCoords[k] = (n-x, y)
    return newCoords
    

def solve(input, a, b, c, d):
    edges = parse(input)
    corners = [u for u, vs in edges.items() if len(vs) == 2]
    coords = assignCoords(edges, corners[0])
    
    for i in range(4):
        v1 = minus(a, coords[1])
        v2 = minus(b, coords[2])
        v3 = minus(c, coords[3])
        if v1 == v2 and v2 == v3:
            print(f'Using vector {v1} on element {d}')
            return plus(coords[d], v1)
        coords = rotate90(coords)
        
    n = max(x for x, _ in coords.values())
    m = max(y for _, y in coords.values())
    
    coords = symmetry(coords, n, m)
    
    for i in range(4):
        v1 = minus(a, coords[1])
        v2 = minus(b, coords[2])
        v3 = minus(c, coords[3])
        if v1 == v2 and v2 == v3:
            print(f'Using vector {v1} on element {d}')
            return plus(coords[d], v1)
        coords = rotate90(coords)
    
    raise RuntimeError('No symmetry matches')


sampleInput = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

print(solve(sampleInput, (11,20), (10,22), (12,20), 7))

print(solve(open('day6.txt').read(), (47,30), (29,59), (56,35), 2026))
