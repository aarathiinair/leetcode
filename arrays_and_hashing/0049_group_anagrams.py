
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

       group_anagrams={}

       for str in strs:

            count=[0]*26

            for ch in str:
                index=ord(ch)-ord('a')
                count[index]+=1

            key=tuple(count)
            if key not in group_anagrams:
                group_anagrams[key]=[]
            
            group_anagrams[key].append(str)
        
        
       return list(group_anagrams.values())

        
     