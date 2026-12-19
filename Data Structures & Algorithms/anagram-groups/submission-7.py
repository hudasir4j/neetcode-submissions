class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashm = {}

        for s in strs:
            freq = [0] * 26

            for c in s:
                freq[ord(c) - ord('a')] += 1


            if tuple(freq) in hashm:
                hashm[tuple(freq)].append(s)
            else:
                hashm[tuple(freq)] = [s]
        
        return list(hashm.values())

