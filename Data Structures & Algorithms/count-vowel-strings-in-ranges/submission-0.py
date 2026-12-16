class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        hashset = {"a", "e", "i", "o", "u"}
        res = []
        prefix = [0] * len(words)
        suffix = [0] * len(words)
        if words[0][0] in hashset and words[0][-1] in hashset:
            prefix[0] = 1
        
        if words[-1][0] in hashset and words[-1][-1] in hashset:
            suffix[-1] = 1

        for i in range(1, len(words)):
            if words[i][0] in hashset and words[i][-1] in hashset:
                prefix[i] += prefix[i-1] + 1
            else:
                prefix[i] = prefix[i-1]
        
        for i in range(len(words) -2 , -1, -1):
            if words[i][0] in hashset and words[i][-1] in hashset:
                suffix[i] += suffix[i+1] + 1
            else:
                suffix[i] = suffix[i+1]
            
        for query in queries:
            if query[0] == 0:
                res.append(prefix[query[1]])
            else:
                res.append(prefix[query[1]] - prefix[query[0]-1])
        return res