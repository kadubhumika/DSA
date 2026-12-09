class Solution:
    def rob(self, nums: list[int]) -> int:
        # okay we will soleve this using 1d grredy apporch
        # here is 2 case
        # n = len(nums)
        # case 1 - > whwen we rob fisrt house nums[0]
        # case2 -> when we rob last house nums[n-1]
        # we will make one recusrion function for selection best
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])

        def selection(houses: list[int]) -> int:
            prev2 = 0
            prev1 = 0
            for money in houses:
                current = max(prev1, prev2 + money)
                prev2 = prev1
                prev1 = current
            return prev1

        case1 = selection(nums[:-1])
        case2 = selection(nums[1:])
        return max(case1, case2)
