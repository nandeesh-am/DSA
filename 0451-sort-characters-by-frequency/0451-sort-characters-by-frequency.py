class Solution:
    def frequencySort(self, s: str) -> str:
        freqchar = {}
        for i in range(len(s)):
            if s[i] in freqchar:
                freqchar[s[i]] += 1
            else:
                freqchar[s[i]] = 1
        sotedchar = sorted(freqchar,key=lambda x:freqchar[x],reverse = True)
        result = ""
        for char in sotedchar:
            if char in freqchar :
                result += freqchar[char] * char
        return result
        