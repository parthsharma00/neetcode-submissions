class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        if k > len(s2):
            return False
        need = {}
        for c in s1:
            need[c] = need.get(c, 0) + 1
        window = {}
        for c in s2[:k]:
            window[c] = window.get(c, 0) + 1
        if window == need:
            return True
        for right in range(k, len(s2)):
            joining = s2[right]
            leaving = s2[right - k]
            window[joining] = window.get(joining, 0) + 1
            window[leaving] -= 1
            if window[leaving] == 0:
                del window[leaving]
            if window == need:
                return True
        return False