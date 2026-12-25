class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""
        need = {}
        for c in t:
            need[c] = need.get(c, 0) + 1
        window = {}
        have, required = 0, len(need)
        best_len, best_l = float("inf"), 0
        left = 0
        for right, c in enumerate(s):
            window[c] = window.get(c, 0) + 1
            if c in need and window[c] == need[c]:
                have += 1
            while have == required:
                if right - left + 1 < best_len:
                    best_len, best_l = right - left + 1, left
                out = s[left]
                window[out] -= 1
                if out in need and window[out] < need[out]:
                    have -= 1
                left += 1
        return "" if best_len == float("inf") else s[best_l:best_l + best_len]