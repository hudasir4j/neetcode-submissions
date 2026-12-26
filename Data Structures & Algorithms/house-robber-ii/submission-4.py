class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        
        if n == 0:
            return 0
        if n == 1:
            return nums[0]


        dp = [0] * (n)
        dp[0] = nums[0]
        dp[1] = max(nums[1], nums[0])

        for i in range(2, n-1):
            dp[i] = max(dp[i - 2] + nums[i], dp[i-1])
        
        dp2 = [0] * (n)
        dp2[0] = nums[1]
        dp2[1] = max(nums[2] if 2<=n-1 else 0, nums[1])

        for i in range(2, n-1):
            dp2[i] = max(dp2[i - 2] + nums[i + 1], dp2[i-1])

        return max(max(dp), max(dp2))