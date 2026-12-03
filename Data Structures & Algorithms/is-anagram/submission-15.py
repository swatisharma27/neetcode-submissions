class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        freq = {}

        if len(s) != len(t):
            return False

        for i in s:
            freq[i] = freq.get(i, 0) + 1

        for i in t:
            freq[i] = freq.get(i, 0) - 1

        return all(i==0 for i in freq.values())
