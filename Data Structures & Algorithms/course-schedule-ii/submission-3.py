from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        result = []

        # indegrees
        indegrees = [0 for i in range(numCourses)]
        # adjacency_map
        adjacency_map = {}
        for course, preq in prerequisites:
            adjacency_map.setdefault(preq, []).append(course)
            indegrees[course] += 1

        from collections import deque
        q = deque()
        for i in range(len(indegrees)):
            if indegrees[i] == 0:
                q.append(i)

        while q:
            size = len(q)
            for _ in range(size):
                curr = q.popleft()
                result.append(curr)

                children = adjacency_map.get(curr, [])
                for child in children:
                    indegrees[child] -= 1
                    if indegrees[child] == 0:
                        q.append(child)

        if len(result) != numCourses:
            return []
        
        return result