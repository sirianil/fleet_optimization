import heapq
from set_up_fleet import FleetGraph

class DijkstrasAlgorithm:
    def __init__(self):
        return
    
    def findShortestPath(self, adj):
        number_of_nodes = len(adj)
        distances = [float('inf')] * number_of_nodes
        distances[0] = 0

        pq = []
        heapq.heappush(pq, (distances[0], 0))

        while pq:
            current_distance, current_node = heapq.heappop(pq)

            if current_distance > distances[current_node]:
                continue

            for neighbor, neighbor_distance in adj[current_node]:
                if distances[neighbor] > neighbor_distance + current_distance:
                    distances[neighbor] = neighbor_distance + current_distance
                    heapq.heappush(pq, (distances[neighbor], neighbor))
        
        return distances

if __name__ == "__main__":
    fleet = FleetGraph(
        [0, 1, 2, 3, 4],
        [
            (0, 1, 4),
            (0, 2, 8),
            (1, 4, 6),
            (2, 3, 2),
            (4, 3, 10),
        ])
    adj = fleet.getAdjacencyList()
    print(adj)
    dijkstras = DijkstrasAlgorithm()
    print(dijkstras.findShortestPath(adj))