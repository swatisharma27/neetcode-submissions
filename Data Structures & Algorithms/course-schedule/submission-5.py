class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        
        result = 0

        # indegrees
        indegrees = [0 for i in range(numCourses)]

        adjacency_map = {} # preq: course
        for course, preq in prerequisites:
            adjacency_map.setdefault(preq, []).append(course)
            indegrees[course] += 1

        # Process the nodes with 0 - independent nodes
        from collections import deque
        q = deque()
        for course in range(len(indegrees)):
            if indegrees[course] == 0:
                q.append(course)

        while q:
            size = len(q)
            for _ in range(size):

                curr = q.popleft()
                result += 1

                children = adjacency_map.get(curr, [])
                for child in children:
                    indegrees[child] -= 1
                    if indegrees[child] == 0:
                        q.append(child)

        return result == numCourses


