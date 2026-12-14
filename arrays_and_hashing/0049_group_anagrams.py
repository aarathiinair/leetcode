
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        group_anagrams={}
        for word in strs:
            fingerprint=[0]*26
            for char in word:
                slot=ord(char)-ord('a')
                fingerprint[slot]+=1
            
            key=tuple(fingerprint)
            if key not in group_anagrams:
                group_anagrams[key] = []
            group_anagrams[key].append(word)
        

        return list(group_anagrams.values())


