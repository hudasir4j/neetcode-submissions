class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        res = []

        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        fre_map = []

        for key, val in freq.items():
            fre_map.append([val, key])
        
        fre_map.sort()

        for i in range(k):
            res.append(fre_map.pop()[1])
        
        return res