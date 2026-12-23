class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26

        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        freq.sort(reverse=True)

        return sum(freq[k:])