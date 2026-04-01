import sys

class HospitalGraph:
    """
    Graph implementation with Dijkstra's shortest path algorithm.
    Why Graph? Hospitals are mazes. Treating departments as Nodes and corridors as Edges 
    (with weights representing walking distance/time) perfectly models interior navigation.
    Time Complexity for Dijkstra: O(V^2) for basic implementation, or O((V + E) log V) with Priority Queue.
    """
    def __init__(self):
        self.graph = {} # Dictionary of Dictionaries: { 'NodeA': {'NodeB': distance, 'NodeC': distance} }
        
    def add_edge(self, node1, node2, weight):
        # Since hospital corridors are 2-way, we add undirected edges
        if node1 not in self.graph:
            self.graph[node1] = {}
        if node2 not in self.graph:
            self.graph[node2] = {}
            
        self.graph[node1][node2] = weight
        self.graph[node2][node1] = weight

    def get_shortest_path(self, start_node, end_node):
        """Dijkstra's Algorithm Implementation"""
        if start_node not in self.graph or end_node not in self.graph:
            return "Invalid source or destination department."

        # Keep track of shortest distances from start
        distances = {node: float('infinity') for node in self.graph}
        distances[start_node] = 0
        
        # Keep track of path
        previous_nodes = {node: None for node in self.graph}
        
        unvisited_nodes = list(self.graph.keys())

        while unvisited_nodes:
            # Find the unvisited node with the smallest distance
            current_node = min(unvisited_nodes, key=lambda node: distances[node])
            
            # If we reached the target, we can stop
            if distances[current_node] == float('infinity'):
                break
                
            # Evaluate all neighbors
            for neighbor, weight in self.graph[current_node].items():
                alternative_route = distances[current_node] + weight
                
                # If we found a faster path, update
                if alternative_route < distances[neighbor]:
                    distances[neighbor] = alternative_route
                    previous_nodes[neighbor] = current_node
                    
            unvisited_nodes.remove(current_node)

        # Backtrack to build the actual path string
        path = []
        current = end_node
        while current is not None:
            path.append(current)
            current = previous_nodes[current]
            
        path.reverse()
        
        if distances[end_node] == float('infinity'):
            return "No path available."
            
        return f"Shortest Path: {' -> '.join(path)} (Total Distance: {distances[end_node]}m)"

    def setup_hospital_map(self):
        """Hardcoding the hospital layout for our project simulation"""
        self.add_edge('Reception', 'Pharmacy', 10)
        self.add_edge('Reception', 'Waiting_Room', 5)
        self.add_edge('Waiting_Room', 'GP_Office', 15)
        self.add_edge('Pharmacy', 'GP_Office', 20)
        self.add_edge('GP_Office', 'X-Ray', 25)
        self.add_edge('Reception', 'Emergency', 12)
        self.add_edge('Emergency', 'Surgery', 30)
        self.add_edge('Surgery', 'ICU', 10)
        self.add_edge('X-Ray', 'Surgery', 15)
