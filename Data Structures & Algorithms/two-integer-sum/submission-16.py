class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            look = target - nums[i]

            if look in nums and nums.index(look) != i:
                res = [i, nums.index(look)]
                res.sort()
                return res
        return []