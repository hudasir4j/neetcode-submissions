class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for key, val in enumerate(nums):
            search = target - val
            if search in nums and nums.index(search) != key:
                res = [key, nums.index(search)]
                res.sort()
                return res
            
        return []