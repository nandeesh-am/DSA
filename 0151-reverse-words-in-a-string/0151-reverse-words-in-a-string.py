class Solution:
    def reverseWords(self, s: str) -> str:
      r = s[::-1]
      n = len(s)
      ans =""
      i=0
      while i < n :
        word = ""
        while i < n and r[i] != " ":
            word += r[i]
            i+=1
        revstr = word[::-1]
        if len(word) > 0:
            ans += (" " + revstr)
        i  += 1
      return ans.strip()

        
        
         
        