class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        answer=[1]*len(nums)

        for i in range(1,len(nums)):
            answer[i]=nums[i-1]*answer[i-1]

        right=1
        for i in range(len(nums)-1,-1,-1):
            answer[i]=answer[i]*right
            right=nums[i]*right

        return answer


    

        

