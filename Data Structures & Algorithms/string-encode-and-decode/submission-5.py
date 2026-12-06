class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            l = len(s)
            new_word = f"{l}#{s}"
            output += new_word
        return output


    def decode(self, s: str) -> List[str]:
        N = len(s)
        result = []
        i = 0
        while i < N:
            cnt = ""
            while s[i] != "#":
                cnt += s[i]
                i += 1

            word = s[i+1: i+1+int(cnt)]
            i = i+1+int(cnt)
            cnt = ""
            result.append(word)
        return result
