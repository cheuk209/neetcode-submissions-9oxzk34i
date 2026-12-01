class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for string in strs:
            prefix_len = len(string)
            encoded_str = f"{prefix_len}:{string}"
            encoded.append(encoded_str)
        return "".join(encoded)
    def decode(self, s: str) -> List[str]:
        res = []
        l = 0
        r = 0
        while r < len(s):
            while s[r] != ":":
                r += 1
            decode_len = int(s[l:r])
            print(decode_len, l, r)
            res.append(s[r+1: r+1+decode_len])
            l = (r+1+decode_len)
            r = l
        return res