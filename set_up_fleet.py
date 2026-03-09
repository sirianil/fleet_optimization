class FleetGraph:
    def __init__(self, vehicles, connections):
        self.adj = {}
        self.num_vehicles = 0
        self.num_connections = 0

        for vehicle in vehicles:
            self.adj[vehicle] = []
            self.num_vehicles = self.num_vehicles + 1

        for connection in connections:
            vehicle1 = connection[0]
            vehicle2 = connection[1]
            cost = connection[2]
            self.adj[vehicle1].append([vehicle2, cost])
            self.adj[vehicle2].append([vehicle1, cost])
            self.num_connections = self.num_connections + 1
    
    def getAdjacencyList(self):
        return self.adj
    
    def neighbors(self, vehicle):
        if vehicle not in self.adj:
            return "vehicle is not in fleet"
        
        connections = self.adj[vehicle]
        neighbors = []
        for connection in connections:
            neighbors.append(connection[0])
        return neighbors
    
    def cost(self, vehicle1, vehicle2):
        connections = self.adj[vehicle1]
        for connection in connections:
            if connection[0] == vehicle2:
                return connection[1]
        return None
    
    def is_connected(self, vehicle1, vehicle2):
        if self.cost(vehicle1, vehicle2) == None:
            return False
        else:
            return True
    
    def numVehicles(self):
        return self.num_vehicles
    
    def numConnections(self):
        return self.num_connections

if __name__ == '__main__':
    fleet = FleetGraph(
        ["V1", "V2", "V3", "V4", "V5"],
        [
            ("V1", "V2", 10),
            ("V1", "V3", 5),
            ("V2", "V4", 3),
            ("V3", "V4", 8),
            ("V4", "V5", 2),
        ])
    print(fleet.neighbors("V1"))
    print(fleet.cost("V2", "V4"))
    print(fleet.cost("V1", "V5"))
    print(fleet.is_connected("V3", "V4"))
    print(fleet.numVehicles())           
    print(fleet.numConnections())
