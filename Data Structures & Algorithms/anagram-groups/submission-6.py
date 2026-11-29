class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grp = {}
        for st in strs:
            
            key = list(st)
            key.sort()
            
            if tuple(key) not in grp:
                grp[tuple(key)] = [st]
            else:
                grp[tuple(key)].append(st)
            
        return list(grp.values())