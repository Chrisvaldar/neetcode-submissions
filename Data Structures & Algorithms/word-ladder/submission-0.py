from collections import defaultdict, deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        wordList.insert(0, beginWord)
        graph = defaultdict(list)

        for i in range(len(wordList) - 1):
            for j in range(i, len(wordList)):
                diffCount = 0
                for k in range(len(wordList[i])):
                    if wordList[i][k] != wordList[j][k]:
                        diffCount += 1
                        if diffCount > 1:
                            continue
                if diffCount == 1:
                    graph[wordList[i]].append(wordList[j])
                    graph[wordList[j]].append(wordList[i])
        print(graph)

        visited = dict()
        q = deque()
        q.append((beginWord, 1))

        while q:
            curr, steps = q.popleft()
            if curr in visited and steps > visited[curr]:
                continue

            visited[curr] = steps

            for word in graph[curr]:
                q.append((word, steps + 1))
            #print(curr, visited)
        
        if endWord not in visited:
            return 0
        return visited[endWord]

