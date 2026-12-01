class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        
        maxS = 1
        ctr = 1
        l = 0
        hashs = set()
        hashs.add(s[l])

        for r in range(1, len(s), 1):
            # logic for moving left side of window
            while (s[r] in hashs):
                hashs.remove(s[l])
                l += 1
                ctr -= 1

            hashs.add(s[r])
            ctr += 1
            r += 1
            maxS = max(ctr, maxS)

        return maxS
