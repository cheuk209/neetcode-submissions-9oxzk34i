from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hashmap = defaultdict(int)
        for char in s1:
            hashmap[char] += 1
        
        len_s1 = len(s1)

        hashmap2 = defaultdict(int)
        l = 0
        for r in range(len(s2)):
            hashmap2[s2[r]] += 1
            while r - l + 1 > len_s1:
                hashmap2[s2[l]] -= 1
                if hashmap2[s2[l]] == 0:
                    del hashmap2[s2[l]]
                l += 1
            print(hashmap2, hashmap)
            if hashmap2 == hashmap:
                return True

        return False
