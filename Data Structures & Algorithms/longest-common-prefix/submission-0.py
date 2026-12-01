class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""

        shortest_length = min(len(s) for s in strs)
        for i in range(shortest_length):
            char = strs[0][i]

            for j in range(len(strs)):
                if strs[j][i] != char:
                    return res

            
            res += char

        return res

        
        