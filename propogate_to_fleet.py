from set_up_fleet import FleetGraph

def propogate_to_fleet(fleet, seed):
    queue = []
    queue.push(seed)

    while len(queue) != 0:
        vehicle = queue.pop()
        print(vehicle + " received update")

        for connection in fleet.neighbors(vehicle):
            queue.push(connection)

    
if __name__ == '__main__':
    fleet = FleetGraph(["V1", "V2", "V3", "V4", "V5", "V6", "V7"],
        [
            ("V1", "V2", 10),
            ("V1", "V3", 5),
            ("V2", "V4", 3),
            ("V3", "V4", 8),
            ("V4", "V5", 2),
            ("V6", "V7", 2),
        ])
    propogate_to_fleet(fleet, "v1")

    