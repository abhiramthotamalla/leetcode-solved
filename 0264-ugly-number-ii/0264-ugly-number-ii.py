class Solution:
    def nthUglyNumber(self, n: int) -> int:
        l=[1]
        visit=set()
        fac=[2,3,5]
        for i in range(n):
            num=heapq.heappop(l)
            if i==n-1:
                return num

            for f in fac:
                if f*num not in visit:
                    heapq.heappush(l,f*num)
                    visit.add(f*num)
        