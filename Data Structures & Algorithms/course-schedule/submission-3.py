from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        TC: O(V+E)
        SC: O(V+E)
        """

        result = []
        indegrees = [0 for i in range(numCourses)]
    
        adjacency = {} # prereq : course
        for course, preq in prerequisites:
            adjacency.setdefault(preq, []).append(course)
            indegrees[course] += 1

        # look for 0 elements - process the independent nodes
        q = deque()
        for course in range(numCourses):
            if indegrees[course] == 0:
                q.append(course)

        while q:
            size = len(q)
            for _ in range(size):
                curr = q.popleft()
                result.append(curr)

                children = adjacency.get(curr, [])
                for child in children:
                    indegrees[child] -= 1
                    if indegrees[child] == 0:
                        q.append(child)

        return len(result) == numCourses




        

   