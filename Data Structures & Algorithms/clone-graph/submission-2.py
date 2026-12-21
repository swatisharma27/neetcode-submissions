"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return None
        from collections import deque
        q = deque()
        q.append(node)

        freq = {}
        freq[node] = Node(val=node.val)

        while q:
            curr = q.popleft()
            clone_curr = freq[curr]

            # neigbors
            for neigh in curr.neighbors:
                if neigh not in freq:
                    freq[neigh] = Node(val=neigh.val)
                    q.append(neigh)

                clone_curr.neighbors.append(freq[neigh])

        return freq[node]
        