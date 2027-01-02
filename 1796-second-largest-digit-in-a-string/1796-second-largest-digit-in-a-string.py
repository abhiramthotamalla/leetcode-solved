class Solution:
    def secondHighest(self, s: str) -> int:
        l=set()
        for i in s:
            if i in "0123456789":
                l.add(int(i))
        l=list(l)
        if len(l)>=2:
            l.sort()
            return l[-2]
        return -1