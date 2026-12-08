class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chk = ''
        max = 0
        for i in range(len(s)):
            if s[i] in chk:
                if len(chk) > max:
                    max = len(chk)
                chk = chk[chk.find(s[i])+1::]
                chk += s[i]
            else:
                chk += s[i]
                if len(chk) > max:
                    max = len(chk)
        return max