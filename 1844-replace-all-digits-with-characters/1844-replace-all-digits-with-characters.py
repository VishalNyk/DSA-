class Solution:
    def replaceDigits(self, s: str) -> str:
        if(len(s)==1):
            return s
        ans=[]
        arr=list(s)
        flag=0
        for i in range(1,len(arr),2):
            a=arr[i-1]
            n=int(arr[i])
            def shift(a,n):
                num=ord(a)+n
                return a+chr(num)
            ans.append(shift(a,n))
            flag=i
        if(len(arr)-flag!=0):
            ans.extend(arr[flag+1:len(arr)])
        return "".join(ans)
        