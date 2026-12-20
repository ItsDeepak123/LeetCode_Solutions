class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        def contribution(is_max):
            left = [-1] * n
            right = [n] * n
            st = []

            for i in range(n):
                while st:
                    j = st[-1]

                    if is_max and nums[j] <= nums[i]:
                        st.pop()
                    elif not is_max and nums[j] >= nums[i]:
                        st.pop()
                    else:
                        break

                if st:
                    left[i] = st[-1]

                st.append(i)

            st = []

            for i in range(n - 1, -1, -1):
                while st:
                    j = st[-1]

                    if is_max and nums[j] < nums[i]:
                        st.pop()
                    elif not is_max and nums[j] > nums[i]:
                        st.pop()
                    else:
                        break

                if st:
                    right[i] = st[-1]

                st.append(i)

            total = 0

            for i in range(n):
                total += nums[i] * (i - left[i]) * (right[i] - i)

            return total

        return contribution(True) - contribution(False)