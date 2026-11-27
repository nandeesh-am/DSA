class Solution:
    def romanToInt(self, s: str) -> int:
        keyval = {"I" : 1,"V" : 5,"X" : 10,"L" :50,"C" : 100,"D" : 500,"M" : 1000}
        result = 0
        for i in range(len(s)):
                if i > 0 and keyval[s[i-1]] < keyval[s[i]]: 
                    result += keyval[s[i]] - 2 * keyval[s[i-1]]
                else:
                    result += keyval[s[i]]
        return result
        