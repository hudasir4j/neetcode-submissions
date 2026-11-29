class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        res = []
        
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        ctr = []

        for key, fre in freq.items():
            ctr.append([fre, key])

        ctr.sort()

        for i in range(k):
            res.append(ctr.pop()[1])


        return res