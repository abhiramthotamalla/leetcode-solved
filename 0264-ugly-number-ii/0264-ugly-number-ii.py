class Solution:
    def nthUglyNumber(self, n: int) -> int:
        l=[1]
        i2,i3,i5=0,0,0
        for i in range(1,n):
            nextn=min(l[i2]*2,l[i3]*3,l[i5]*5)
            l.append(nextn)
            if nextn==l[i2]*2:
                i2+=1
            if nextn==l[i3]*3:
                i3+=1
            if nextn==l[i5]*5:
                i5+=1
        return l[n-1]