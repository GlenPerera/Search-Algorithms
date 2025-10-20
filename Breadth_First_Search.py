from collections import deque


tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}



def breadth_first_Search(tree, start, goal):
    queue = deque([start])
    visited = set()


    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in tree[node]:
                new_path = path + [neighbor]
                queue.append(new_path)

    return None

#Run
print(breadth_first_Search(tree, 'A', 'G'))