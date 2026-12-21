class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if len(s) == 0:
            return 0

        length = 1
        maxLength = 1

        l = 0
        chars = set(s[l])

        for r in range(1, len(s)):
            while s[r] in chars:
                chars.remove(s[l])
                l += 1
                length -= 1
            
            chars.add(s[r])
            length += 1
            maxLength = max(maxLength, length)
        
        return maxLength

