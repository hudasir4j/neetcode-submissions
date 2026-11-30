class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = [1] * len(nums)

        pref = 1
        for i in range(1, len(nums), 1):
            res[i] = pref * nums[i - 1]
            pref = res[i]
        
        
        postf = nums[len(nums) - 1]
        print("postf: ", postf)

        for i in range(len(nums) - 2, -1, -1):
            res[i] *= postf
            postf *= nums[i]
        
        return res