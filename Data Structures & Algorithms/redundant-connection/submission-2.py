class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # edge case
        n = len(edges)

        parent = [i for i in range(n+1)]
        size = [1] * (n+1)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return False

            if size[root_a] < size[root_b]:
                root_a, root_b = root_b, root_a

            parent[root_b] = root_a
            size[root_a] += size[root_b]
            return True

        output = []
        for a, b in edges:
            if not union(a, b):
                output = [a, b]

        return output


            
