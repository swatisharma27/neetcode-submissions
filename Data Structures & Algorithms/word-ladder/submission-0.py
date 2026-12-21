class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        if endWord not in wordList:
            return 0

        q = deque()
        q.append((beginWord, 1))

        visited = set()
        visited.add(beginWord)

        while q:
            word, steps = q.popleft()

            if word == endWord:
                return steps

            for nextWord in wordList:
                if nextWord in visited:
                    continue

                diff = 0
                for i in range(len(word)):
                    if word[i] != nextWord[i]:
                        diff += 1

                if diff == 1:
                    visited.add(nextWord)
                    q.append((nextWord, steps+1))

        return 0