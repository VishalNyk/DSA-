class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total=sum(nums)
        leftSum=0
        n=len(nums)
        minDiff=float('inf')
        minIndex=0
        for i in range(n):
            leftSum+=nums[i]
            leftAvg=leftSum//(i+1)
            rightCount=n-i-1
            rightSum=total-leftSum
            rightAvg=rightSum//rightCount if rightCount else 0

            absDiff=abs(leftAvg-rightAvg)
            if(minDiff>absDiff):
                minDiff=absDiff
                minIndex=i
        return minIndex
            
            

