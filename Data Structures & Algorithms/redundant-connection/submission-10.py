from collections import defaultdict
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        groups = dict()
        groups_list = defaultdict(list)
        redundant = None

        for edge in edges:
            a, b = edge[0], edge[1]
            if a not in groups:
                if b not in groups:
                    groups[a] = a
                    groups[b] = a
                    groups_list[groups[a]].append(a)
                    groups_list[groups[a]].append(b)
                else:
                    groups[a] = groups[b]
                    groups_list[groups[b]].append(a)
            elif a in groups:
                if b not in groups:
                    groups[b] = groups[a]
                    groups_list[groups[a]].append(b)
                else:
                    if groups[a] == groups[b]:
                        redundant = edge
                        continue
                    if len(groups_list[groups[a]]) > len(groups_list[groups[b]]):
                        for node in groups_list[groups[b]]:
                            groups[node] = groups[a]
                            groups_list[groups[a]].append(node)
                    else:
                        for node in groups_list[groups[a]]:
                            groups[node] = groups[b]
                            groups_list[groups[b]].append(node)
        return redundant