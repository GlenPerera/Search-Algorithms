#Tree Search algorithm code

#Define a simple tree structure using a dictionary
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

#Depth first search (DFS) algorithm
def depth_first_search(tree, start, goal, path=[]):
    path = path + [start] #Add current node to path

    if start == goal:
        return path #Goal found!

    if start not in tree:
        return None

    for node in tree[start]:
        if node not in path:
            new_path = depth_first_search(tree, node, goal, path)
            if new_path:
                return new_path

    return None #No path found


#Run the search
start_node = 'A'
goal_node = 'G'
result = depth_first_search(tree, start_node, goal_node)

print("Path found: " if result else "No path found")
print(result)