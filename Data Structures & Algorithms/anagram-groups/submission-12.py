class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        """
        ["act","pots","tops","cat","stop","hat"]

        n * klogk

        freq= {"act": [act, cat, ], "opst":[tops, pots, stop]}


        act= [1,0,1,0,0,0,...1]
        k * n
        
        """

        freq = {}

        for word in strs:
            count = [0] * 26

            for ch in word:
                idx = ord(ch) - ord("a")
                count[idx] += 1

            freq.setdefault(tuple(count), []).append(word)

        return list(freq.values())
