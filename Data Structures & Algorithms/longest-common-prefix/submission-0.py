class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = strs[0] # = b

        for i in range(1, len(strs)):
            j = 0 # rem i = 1
            while j < min(len(prefix), len(strs[i])):
                if prefix[j] != strs[i][j]:
                    break
                j +=1
            prefix = prefix[:j]
        return prefix