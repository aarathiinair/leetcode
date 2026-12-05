
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen={}

        for i,num in enumerate(nums):
            
            complement=target-num

            if complement in seen:
                return [i, seen[complement] ]
            
            else:
                seen[num]=i

s=Solution()
print(s.twoSum([2,7,11,15],9))




 