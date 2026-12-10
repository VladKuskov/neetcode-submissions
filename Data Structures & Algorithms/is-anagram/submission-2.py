class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # anagram if same letter appears same number of times
        # same length
        if len(s) != len(t):
            return False

        count_s = {}
        for char in s:
            if char not in count_s:
                count_s[char] = 0
            count_s[char] += 1

        count_t = {}
        for char in t:
            if char not in count_t:
                count_t[char] = 0
            count_t[char] += 1

        return count_s == count_t