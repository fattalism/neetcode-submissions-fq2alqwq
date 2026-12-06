class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (2*n)

        for i in range(len(ans)):
            curr = i%n
            ans[i] = nums[curr]

        return ans