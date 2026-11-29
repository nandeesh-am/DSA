class Solution:
    def beautySum(self, s: str) -> int:
        total = 0
        for i in range(len(s)):
            freq = [0] * 26
            for j in range(i,len(s)):
                freq[ord(s[j]) - ord('a')]  += 1
                maxmum = max(freq)
                minmum = min(x for x in freq if x > 0)
                total += maxmum - minmum
        return total
        