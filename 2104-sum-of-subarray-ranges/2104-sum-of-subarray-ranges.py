from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        # Sum of subarray minimums
        prev = [-1] * n
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] > nums[i]:
                stack.pop()
            prev[i] = stack[-1] if stack else -1
            stack.append(i)

        nxt = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] >= nums[i]:
                stack.pop()
            nxt[i] = stack[-1] if stack else n
            stack.append(i)

        min_sum = 0
        for i in range(n):
            min_sum += nums[i] * (i - prev[i]) * (nxt[i] - i)

        # Sum of subarray maximums
        prev = [-1] * n
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] < nums[i]:
                stack.pop()
            prev[i] = stack[-1] if stack else -1
            stack.append(i)

        nxt = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and nums[stack[-1]] <= nums[i]:
                stack.pop()
            nxt[i] = stack[-1] if stack else n
            stack.append(i)

        max_sum = 0
        for i in range(n):
            max_sum += nums[i] * (i - prev[i]) * (nxt[i] - i)

        return max_sum - min_sum