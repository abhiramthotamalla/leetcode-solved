class Solution:
    def minLights(self, lights: list[int]) -> int:
        c=0
        for i in range(len(lights)):
            if lights[i]>0:
                if c>lights[i]:
                    c-=1
                c=max(c,lights[i])
                # print(c)
            else:
                if c>0:
                    c-=1
                    lights[i]="f"

        c=0
        for i in range(len(lights)-1,-1,-1):
            if lights[i]!="f" and lights[i]>0:
                c=max(c,lights[i])
            else:
                if c>0:
                    c-=1
                    lights[i]="f"
        # print(lights)

        res=0
        i=0
        while(i<len(lights)):
            c=0
            while (i<len(lights)) and (lights[i]==0):
                c+=1
                i+=1
            if c!=0:
                if c%3==0:
                    res+=c//3
                else:
                    res+=c//3
                    res+=1
            i+=1
        return res

        return 0