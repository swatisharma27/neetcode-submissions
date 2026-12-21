class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        """
        TC: O(V+E)
        SC: O(V)
        """
       
        # edge case
        if len(edges) < n-1:
            return False

        parent = [i for i in range(n)]
        size = [1] * n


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


        for a, b in edges:
            if not union(a, b):
                return False

        return True



