class ProductOfNumbers:

    def __init__(self):
        self.l=[1]

    def add(self, num: int) -> None:

        if num==0:
            self.l=[1]
        else:
            self.l.append(num*self.l[-1])
        
    
    def getProduct(self, k: int) -> int:
        n=len(self.l)-1
        if k>n:
            return 0
        return self.l[n]//self.l[n-k]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)