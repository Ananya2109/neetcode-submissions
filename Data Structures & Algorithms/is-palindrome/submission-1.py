import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = re.sub(r'[^a-zA-z0-9]',"",s).lower()
        l = 0
        r = len(s) - 1
        return st == st[::-1]
    

        