class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        nums.sort()
        nums.sort()
        n = len(nums)

        arr = sorted(map(abs, nums))

        ans = 100000 * arr[-1] * arr[-2]

        if n >= 4:
            ans = max(ans, nums[-1] * nums[-2] * nums[-3])
            ans = max(ans, nums[0] * nums[1] * nums[-1])

        return ans