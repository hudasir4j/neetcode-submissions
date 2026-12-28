class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = {}
        res = []

        for n in nums:
            freq[n] = freq.get(n,0) + 1
        
        freq_map = []

        for key, val in freq.items():
            freq_map.append([val, key])
        
        freq_map.sort()

        for i in range(k):
            res.append(freq_map.pop()[1])
        
        return res

