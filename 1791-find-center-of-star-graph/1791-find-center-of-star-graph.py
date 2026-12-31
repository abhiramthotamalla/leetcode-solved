class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d=dict()
        for p,q in edges:
            d[p]=d.get(p,0)+1
            d[q]=d.get(q,0)+1
        p=0
        res=0   
        for i in d:
            if d[i]>p:
                res=i
                p=d[i]
        # print(d)
        return res