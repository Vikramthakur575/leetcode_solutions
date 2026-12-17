
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [2] * n
        right = [2] * n

        left[0] = 1
        right[n - 1] = 1

        # Build left DP
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        # Build right DP
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1

        ans = max(left)

        # Try replacing each element
        for i in range(n):

            # Extend from left
            if i > 0:
                ans = max(ans, left[i-1] + 1)

            # Extend from right
            if i < n-1:
                ans = max(ans, right[i+1] + 1)

            # Connect both sides
            if 0 < i < n-1:

                diff = nums[i+1] - nums[i-1]

                if diff % 2 == 0:
                    d = diff // 2

                    # Count immediate neighbors
                    l = 1
                    r = 1

                    # Extend left if difference matches
                    if i >= 2 and nums[i-1] - nums[i-2] == d:
                        l = left[i-1]

                    # Extend right if difference matches
                    if i+2 < n and nums[i+2] - nums[i+1] == d:
                        r = right[i+1]

                    ans = max(ans, l + 1 + r)

        return min(ans, n)
