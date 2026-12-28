# LeetCode #387: First Unique Character in a String
# Approach: Two-pass frequency dictionary
# Time: O(n) | Space: O(1) (at most 26 lowercase English letters)

class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        for i, ch in enumerate(s):
            if freq[ch] == 1:
                return i

        return -1
