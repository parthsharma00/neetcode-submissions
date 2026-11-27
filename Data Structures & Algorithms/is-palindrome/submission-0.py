class Solution:
    def isPalindrome(self, s: str) -> bool:
        palchk = ''
        palchk_rev = ''
        for i in s:
            if i.isalnum() == True:
                palchk = palchk + i.lower()
                palchk_rev = i.lower() + palchk_rev
        if palchk == palchk_rev:
            print(palchk,palchk_rev)
            return True
        else:
            print(palchk,palchk_rev)
            return False
            