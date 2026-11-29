class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in nums and nums.index(complement) != i:
                res.append(nums.index(complement))
                res.append(i)
                res.sort()
                return res
        
        return []