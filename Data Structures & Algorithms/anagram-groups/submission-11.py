class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        freq = {}
        for word in strs:
            count = [0] * 26
            for ch in word:
                ch_indx = ord(ch) - ord('a')
                count[ch_indx] += 1

            freq.setdefault(tuple(count), []).append(word) 

        return list(freq.values())

