def generate_dfs_path():
    code = '''from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self,u,v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def iterative_dfs(self, start, end):
        if start == end:
            return [start]

        visited = set()
        stack = [(start, [start])]

        while stack:
            current_vertex, path = stack.pop()

            if current_vertex in visited:
                continue

            visited.add(current_vertex)

            for neighbour in self.graph[current_vertex]:
                if neighbour not in visited:
                    if neighbour == end:
                        return path + [neighbour]
                    stack.append((neighbour, path + [neighbour]))

        return None


if __name__ == "__main__":
    g = Graph()

    g.add_edge(1,2)
    g.add_edge(1,3)
    g.add_edge(2,4)
    g.add_edge(2,5)
    g.add_edge(3,6)
    g.add_edge(3,7)
    g.add_edge(4,8)
    g.add_edge(4,9)
    g.add_edge(5,10)
    g.add_edge(5,11)
    g.add_edge(6,12)
    g.add_edge(6,13)
    g.add_edge(7,14)
    g.add_edge(7,15)

    start_vertex = 1
    end_vertex = 9

    result = g.iterative_dfs(start_vertex,end_vertex)

    if result:
        print(f"path from {start_vertex} to {end_vertex}: {result}")
    else:
        print("no path found")
'''

    with open("dfs_path_program.py", "w") as f:
        f.write(code)

    print("✅ dfs_path_program.py created!")