import sys
import math
import heapq


def display_grid(grid):
    for row in grid:
        print('\t'.join(str(cell) for cell in row))

def parse_input(file_path):
    with open(file_path, 'r') as file:
        data = file.read().strip().splitlines()
    
    data = [tuple(map(int, [elt for elt in line.split(',')])) for line in data]
    return data


def dsu_find(parent, x):
    if parent[x] != x:
        return dsu_find(parent, parent[x])
    return x

def dsu_union(parent, rank, x, y):
    x_root = dsu_find(parent, x)
    y_root = dsu_find(parent, y)

    if rank[x_root] < rank[y_root]:
        parent[x_root] = y_root
        rank[y_root] += rank[x_root]
    else:
        parent[y_root] = x_root
        rank[x_root] += rank[y_root]
    
    return parent, rank
    
def dsu_connected(parent, x, y):
    return dsu_find(parent, x) == dsu_find(parent, y)


def solve(data, LIMIT=1000):
    heap = []
    heapq.heapify(heap)
    
    for idx1 in range(len(data)):
        point_1 = data[idx1]
        for idx2 in range(idx1 + 1, len(data)):
            point_2 = data[idx2]

            dist = math.dist(point_1, point_2)
            heapq.heappush(heap, (dist, idx1, idx2))
    
    parents = [i for i in range(len(data))]
    ranks = [1 for _ in range(len(data))]
    
    connections = 0
    while heap and connections < LIMIT:
        connections += 1 # even if it does nothing, we count it
        dist, idx1, idx2 = heapq.heappop(heap)
        if not dsu_connected(parents, idx1, idx2):
            parents, ranks = dsu_union(parents, ranks, idx1, idx2)

    # result is mul of top 3 ranks
    print(math.prod(sorted(ranks, reverse=True)[:3]))


def solve_part2(data):
    heap = []
    heapq.heapify(heap)
    
    for idx1 in range(len(data)):
        point_1 = data[idx1]
        for idx2 in range(idx1 + 1, len(data)):
            point_2 = data[idx2]

            dist = math.dist(point_1, point_2)
            heapq.heappush(heap, (dist, idx1, idx2))
    
    parents = [i for i in range(len(data))]
    ranks = [1 for _ in range(len(data))]
    
    # keep going until all are connected
    while heap:
        dist, idx1, idx2 = heapq.heappop(heap)
        if not dsu_connected(parents, idx1, idx2):
            parents, ranks = dsu_union(parents, ranks, idx1, idx2)

            if max(ranks) == len(data):
                print(data[idx1][0] * data[idx2][0])
                break
        

def main():
    input_path = sys.argv[1]
    data = parse_input(input_path)
    # display_grid(data)
    solve(data, LIMIT=10)
    solve_part2(data)
    
    return 0

if __name__ == "__main__":
    exit(main())