class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexes = {}
        for i, val in enumerate(nums):
            look = target - val
            if look in indexes and indexes[look] != i:
                return [indexes[look], i]
            indexes[val] = i
        
        return []