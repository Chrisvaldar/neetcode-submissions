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
            if curr in visited and steps >= visited[curr]:
                continue

            visited[curr] = steps

            for word in graph[curr]:
                q.append((word, steps + 1))
            #print(curr, visited)
        
        if endWord not in visited:
            return 0
        return visited[endWord]

# Time Complexity: O(n^2 * m), where n is the number of words in wordList and m is the length of all words (uniform). This cost is for building the graph. The BFS itself is O(V + E), where V here is at most n and E is at most n^2 (each word can point to all other words), but it gets dominated so hence O(n^2 * m). Keep in mind that n <= 100 and m <= 10.

# Space Complexity: O(n^2) for the graph, not multiplied by m cause the we're just storing references to words that already exist. There's the queue and visited stuff, but that gets dominated by how big the graph is.