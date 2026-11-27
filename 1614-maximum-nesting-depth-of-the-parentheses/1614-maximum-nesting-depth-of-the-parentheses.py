class Solution:
    def maxDepth(self, s: str) -> int:
        curr = 0
        res = 0
        for i in s:
            if i == "(":
                curr += 1
            if i == ")":
                curr -= 1
            if curr > res :
                res = curr
        return res
              

        