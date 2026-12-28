from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        class Node:
            def __init__(self, val):
                self.val = val
                self.next = []
                self.incount = 0
        res = []
        nodes = [Node(i) for i in range(numCourses)]

        for prereq in prerequisites:
            a, b = prereq
            nodes[b].next.append(a)
            nodes[a].incount += 1
        
        q = deque()
        for node in nodes:
            if node.incount == 0:
                q.append(node)
        
        while q:
            curr = q.popleft()
            for neighbor in curr.next:
                nodes[neighbor].incount -= 1
                if nodes[neighbor].incount == 0:
                    q.append(nodes[neighbor])
            res.append(curr.val)
        for node in nodes:
            if node.incount != 0:
                return []
        return res
        
            