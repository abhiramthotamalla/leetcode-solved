class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i,n=0,len(s)-1
        while(i<=n):
            if s[i]==s[n]:
                return i
            i+=1
            n-=1
        return -1