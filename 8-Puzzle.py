import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def solvable(s):
    a = [x for x in s if x != 0]
    count = 0

    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            if a[i] > a[j]:
                count += 1

    return count % 2 == 0

def h(s):
    d = 0

    for i, x in enumerate(s):
        if x != 0:
            r, c = divmod(i, 3)
            gr, gc = divmod(x - 1, 3)
            d += abs(r - gr) + abs(c - gc)

    return d

def moves(s):
    z = s.index(0)
    r, c = divmod(z, 3)
    result = []

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            a = list(s)
            a[z], a[j] = a[j], a[z]
            result.append(tuple(a))

    return result

def solve():
    pq = [(h(start), 0, start)]
    cost = {start: 0}
    parent = {}

    while pq:
        f, g, s = heapq.heappop(pq)

        if g > cost[s]:
            continue

        if s == goal:
            path = []

            while s in parent:
                path.append(s)
                s = parent[s]

            path.append(start)
            return path[::-1]

        for nxt in moves(s):
            ng = g + 1

            if ng < cost.get(nxt, float('inf')):
                cost[nxt] = ng
                parent[nxt] = s
                heapq.heappush(pq, (ng + h(nxt), ng, nxt))

    return None

if solvable(start):
    path = solve()

    if path:
        for s in path:
            for i in range(0, 9, 3):
                print(s[i:i+3])
            print()

        print("Moves:", len(path) - 1)
    else:
        print("No solution")
else:
    print("Puzzle is not solvable")
