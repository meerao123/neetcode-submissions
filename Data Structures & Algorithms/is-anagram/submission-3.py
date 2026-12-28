class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic_s={}
        for c in s:
            dic_s[c]=dic_s.get(c,0)+1
        dic_t={}
        for c in t:
            dic_t[c]=dic_t.get(c,0)+1
        if dic_s==dic_t:
            return True
        else:
            return False
        