class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # check if the length of the 2 strings are the same
        if len(s) != len(t):
            return False
        # sort each list
        sorted_s = sorted(s)
        sorted_t = sorted(t)
        # if the both sorted list are the same; return true
        if sorted_s == sorted_t:
            return True
        return False