from typing import Dict, List

class Light:
    id: int
    connections: List[int]

    def __init__(self, id: int):
        self.id = id
        self.connections = []

    def __repr__(self) -> str:
        return f"{self.id}: {len(self.connections)}"

def run_part1(path: str) -> int:
    with open(path) as f:
        light_strs = [line.rstrip() for line in f.readlines()]
    lights = {}
    for s in light_strs:
        parts = s.split("-")
        i = int(parts[0])
        if i not in lights:
            i_light = Light(i)
            lights[i] = i_light
        else:
            i_light = lights[i]
        connections = parts[1].split(",")
        for connection in connections:
            connection = int(connection)
            i_light.connections.append(connection)
            if connection not in lights:
                new_light = Light(connection)
            else:
                new_light = lights[connection]
            new_light.connections.append(i)
            lights[connection] = new_light
    # We're gonna grab one of the corner nodes
    starter_node = sorted(lights.values(), key=lambda x: len(x.connections))[0].id
    return level_traversal(starter_node, lights)

def level_traversal(starter_node: int, lights: Dict[int, Light]) -> int:
    # First we need to paint the edges
    edges = set()
    queue = [starter_node]
    while queue:
        cur = queue[0]
        queue = queue[1:]
        light = lights[cur]
        if cur in edges or len(light.connections) > 3:
            continue
        edges.add(cur)
        for conn in light.connections:
            queue.append(conn)
    # Edges are painted, now we proceed inward one step at a time
    while len(edges) < len(lights):
        lvl_edges = edges.copy()
        for edge in lvl_edges:
            queue = queue[1:]
            light = lights[edge]
            for conn in light.connections:
                next_light = lights[conn]
                if conn in edges or len(next_light.connections) < 4:
                    continue
                edges.add(conn)
                if len(edges) == len(lights):
                    return conn
    return -1
