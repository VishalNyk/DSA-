class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        count=0
        s=list(hamsters)
        for i in range(len(s)):
            if(s[i]!='H'):
                continue
            if(i>0 and s[i-1]=='B'):
                continue
            if(i+1<len(s) and s[i+1]=='.'):
                s[i+1]='B'
                count+=1
            elif(i>0 and s[i-1]=='.'):
                s[i-1]='B'
                count+=1
            else:
                return -1
        return count
            
        