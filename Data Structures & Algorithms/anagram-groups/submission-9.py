class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq={}
        for word in strs:
            key=[0]*26
            for ch in word:
                key[ord(ch)-ord('a')]+=1
            key_str=tuple(key)
            if key_str not in freq:
                freq[key_str]=[word]
            else:
                freq[key_str].append(word)
        return list(freq.values())
            
        