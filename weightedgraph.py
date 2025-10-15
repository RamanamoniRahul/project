import heapq
import math

class WeightedGraph:
    def __init__(self):
	self.adj = {}


    def add_node(self, node_id):
        if node_id not in self.adj:
            self.adj[node_id] = {}

    def remove_node(self, node_id):
        if node_id not in self.adj:
            print(f"Error: Node '{node_id}' not found.")
            return

                del self.adj[node_id]

        
        for node in self.adj:
            if node_id in self.adj[node]:
                del self.adj[node][node_id]

    def add_edge(self, from_id, to_id, weight, directed=False):
        
        if from_id not in self.adj:
            self.add_node(from_id)
        if to_id not in self.adj:
            self.add_node(to_id)
            
        if weight < 0:
            raise ValueError("Dijkstra's algorithm does not support negative weights.")

        
        self.adj[from_id][to_id] = weight

       
        if not directed:
            self.adj[to_id][from_id] = weight

    def get_neighbors(self, node_id):
        
        if node_id in self.adj:
            return self.adj[node_id]
        return {}
    
   

    def shortest_path(self, start_id, end_id):
        if start_id not in self.adj or end_id not in self.adj:
            return [], -1  # Path/Cost for non-existent nodes

        
        priority_queue = [(0, start_id)]
        
        
        distances = {node: math.inf for node in self.adj}
        distances[start_id] = 0
        
        
        predecessors = {node: None for node in self.adj}

        
        while priority_queue:
            current_dist, current_node = heapq.heappop(priority_queue)

            
            if current_dist > distances[current_node]:
                continue
            
            
            if current_node == end_id:
                break
            
            
            for neighbor, weight in self.adj[current_node].items():
                distance_to_neighbor = current_dist + weight
                
                
                if distance_to_neighbor < distances[neighbor]:
                    distances[neighbor] = distance_to_neighbor
                    predecessors[neighbor] = current_node
                    heapq.heappush(priority_queue, (distance_to_neighbor, neighbor))

        
        path = []
        cost = distances[end_id]
        
        
        if cost == math.inf:
            return [], -1

        current = end_id
        while current is not None:
            path.append(current)
            current = predecessors[current]
        
        
        path.reverse()
        
	return path, cost