class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n

        left = [2] * n
        right = [2] * n

        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1

        ans = max(max(left), max(right))

        for i in range(n):
            if i == 0:
                ans = max(ans, right[1] + 1)
            elif i == n-1:
                ans = max(ans, left[n-2] + 1)
            else:
                d = nums[i+1] - nums[i-1]

                if d % 2 == 0:
                    d //= 2

                    l = left[i-1] if i >= 2 and nums[i-1] - nums[i-2] == d else 1
                    r = right[i+1] if i+2 < n and nums[i+2] - nums[i+1] == d else 1

                    ans = max(ans, l + r + 1)

                ans = max(ans, left[i-1] + 1, right[i+1] + 1)

        return min(ans, n)