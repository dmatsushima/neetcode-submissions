class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = list(s)
        t_list = list(t)
        s_anagram = sorted(s_list)
        t_anagram = sorted(t_list)
        if s_anagram == t_anagram:
            return True
        return False