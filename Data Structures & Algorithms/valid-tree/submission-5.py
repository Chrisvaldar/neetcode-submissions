from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n -1:
            return False
        graph = defaultdict(list)
        counter = 0
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        visited = set()
        stack = [0]
        seenEdges = set()
        numEdges = 0

        while stack:
            curr = stack.pop()
            visited.add(curr)
            for neighbor in graph[curr]:
                currEdge = {neighbor, curr}
                if currEdge not in seenEdges:
                    seenEdges.add(frozenset(currEdge))
                    numEdges += 1
                    stack.append(neighbor)
        if numEdges > n - 1 or len(visited) != n:
            return False
        return True

# Time Complexity: O(n + E) as normal DFS
# Space Complexity: O(n + E), visited array (n nodes) and storing our own versoin of graph is obv O(V + E)
