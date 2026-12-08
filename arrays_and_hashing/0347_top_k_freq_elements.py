from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts=Counter(nums)

        buckets=[[] for _ in range(len(nums)+1)]

        for key,count in counts.items():
            buckets[count].append(key)

        answer=[]

        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                    answer.append(num)
                    if len(answer)==k:
                        return answer

        
       
       


            

        