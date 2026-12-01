class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if nums == []:
            return 0
        
        maxctr = 1
        curctr = 1
        
        nums.sort()

        for i in range(len(nums) - 1):
            next_val = nums[i + 1]
            if next_val == nums[i] + 1:
                curctr += 1
                maxctr = max(curctr, maxctr)
            elif next_val == nums[i]:
                continue
            else:
                curctr = 1
        
        return maxctr
