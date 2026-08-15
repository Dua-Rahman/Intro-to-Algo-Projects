import heapq

class Node:
    def __init__(self, position, parent=None, g=0, h=0):
        self.position = position
        self.parent = parent
        self.g = g  # Cost from start to this node
        self.h = h  # Heuristic cost from this node to goal
        self.f = g + h  # Total cost (f = g + h)

    def __lt__(self, other):
        return self.f < other.f  # Comparison based on f-value for priority queue


def a_star(start, end, graph, heuristic):
    open_set = []
    closed_set = set()

    start_node = Node(start, None, 0, heuristic(start, end))
    heapq.heappush(open_set, start_node)

    while open_set:
        current_node = heapq.heappop(open_set)
        closed_set.add(current_node.position)

        if current_node.position == end:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1]  # Return reversed path

        for neighbor in graph[current_node.position]:
            if neighbor in closed_set:
                continue

            g_cost = current_node.g + graph[current_node.position][neighbor]
            h_cost = heuristic(neighbor, end)
            neighbor_node = Node(neighbor, current_node, g_cost, h_cost)

            if not any(node.position == neighbor and node.f <= neighbor_node.f for node in open_set):
                heapq.heappush(open_set, neighbor_node)

    return None  # Return None if no path exists


def example_heuristic(position, end):
    # Simple Manhattan distance heuristic for 2D grid (modify for your case)
    return abs(position[0] - end[0]) + abs(position[1] - end[1])


# Example graph for testing (adjacency list representation)
graph = {
    (0, 0): {(0, 1): 1, (1, 0): 1},
    (0, 1): {(0, 0): 1, (1, 1): 1},
    (1, 0): {(0, 0): 1, (1, 1): 1},
    (1, 1): {(0, 1): 1, (1, 0): 1},
}

start = (0, 0)
end = (1, 1)

# Run A* algorithm
path = a_star(start, end, graph, example_heuristic)
print("Path found:", path)