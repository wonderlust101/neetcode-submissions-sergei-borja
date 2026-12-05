class Solution:

    def encode(self, strs: List[str]) -> str:
        res = '' 

        for w in strs:
            res += f"{len(w)}#{w}"
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            j += 1

            i = j

            res.append(s[i:j + length])

            i += length

        return res