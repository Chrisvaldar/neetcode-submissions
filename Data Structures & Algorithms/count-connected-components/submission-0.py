from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        graph = defaultdict(list)

        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])
        component = 0

        for i in range(n):
            if i not in visited:
                component += 1
                stack = [i]
                while stack:
                    curr = stack.pop()
                    visited.add(curr)

                    for neighbor in graph[curr]:
                        if neighbor not in visited:
                            stack.append(neighbor)

        return component