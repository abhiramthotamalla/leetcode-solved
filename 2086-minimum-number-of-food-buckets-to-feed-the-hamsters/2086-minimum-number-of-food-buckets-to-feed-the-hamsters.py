class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        res=0
        h=list(hamsters)
        i=0
        while i <(len(hamsters)):
            if h[i]=="H":
                if i+1<len(h) and h[i+1]==".":
                    h[i+1]="P"
                    res+=1
                    i+=2
                elif i>0 and h[i-1]==".":
                    h[i-1]="P"
                    res+=1
                else:
                    return -1
            i+=1
        # print(h)
        return res