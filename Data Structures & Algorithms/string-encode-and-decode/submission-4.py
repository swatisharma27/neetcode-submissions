class Solution:

    def encode(self, strs: List[str]) -> str:
        output = []
        for s in strs:
            l = len(s)
            output.append(f"{l}#{s}")

        return "".join(output)

    def decode(self, s: str) -> List[str]:

        N = len(s)
        result = []
        i = 0
        lngth = ""
        while i < N:
            
            while s[i] != "#":
                lngth += s[i]
                i += 1

            word = s[i+1: i+1+int(lngth)]
            result.append(word)
            i = i+1+int(lngth)
            lngth = ""

        return result