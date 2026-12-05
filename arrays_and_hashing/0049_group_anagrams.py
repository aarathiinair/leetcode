
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        
      seen={}

      for word in strs:

        unique_id_list=[0]*26
        for char in word:
            char=ord(char)-ord('a')
            unique_id_list[char]+=1

        key = tuple(unique_id_list)
        if key not in seen:
            seen[key]=[]
        
        seen[key].append(word)

        
      return list(seen.values())


