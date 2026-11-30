class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t):
            return ""
        hashmap_of_t = {}
        hashmap_of_s = {}
        for char in t:
            hashmap_of_t[char]= hashmap_of_t.get(char,0)+1
        need = len(hashmap_of_t)
        have = 0 
        min_substring = ""
        min_len_substring = len(s)
        l = 0
        for r in range(len(s)):
            character_r = s[r]
            hashmap_of_s[character_r] = hashmap_of_s.get(character_r,0)+1
            if hashmap_of_s[character_r]==hashmap_of_t.get(character_r,0):
                have+=1
                while(have==need):
                    substring_length = r-l+1
                    if substring_length<=min_len_substring:
                        min_len_substring=substring_length
                        min_substring = s[l:r+1]
                    character = s[l]
                    l+=1
                    hashmap_of_s[character]-=1
                    if hashmap_of_s[character]<hashmap_of_t.get(character,0):
                        have-=1
        return min_substring
        
        