class Solution(object):
    def plusOne(self, digits):
        nums=0
        result=[]
        for i in digits:
            nums=nums*10+i
        n=nums+1
        while n>0:
            digits=n%10
            result.append(digits)
            n//=10
        result.reverse()
        return result
        