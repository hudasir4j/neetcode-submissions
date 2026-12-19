class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        
        pref = [1] * len(nums)
        for i in range(1, len(nums)):
            pref[i] = nums[i - 1] * pref[i - 1]

        post = [1] * len(nums)
        for i in range(len(nums) - 2, -1, -1):
            post[i] = nums[i + 1] * post[i + 1]
        
        
        for i in range(len(nums)):
            res[i] = pref[i] * post[i]
        
        return res