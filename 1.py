from collections import deque

def bfd(graph, start):
    visited = {start}
    queue = deque()

    while queue:
        vertex = queue.popleft()

        print(vertex)

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

def bfs_distance(graph, start):
    distance = [-1] * len(graph)

    queue = deque([start])
    distance[start] = 0

    while queue:
        vertex = queue.popleft()

        for neighbour in graph[vertex]:
            if distance[neighbour] == -1:
                distance[neighbour] = distance[vertex] + 1
                queue.append(neighbour)
    return distance