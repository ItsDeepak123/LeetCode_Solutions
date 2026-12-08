class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = 0
        n = len(hamsters)
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                if i > 0 and hamsters[i - 1] == 'B':
                    i += 1
                elif i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    hamsters = hamsters[:i + 1] + 'B' + hamsters[i + 2:]
                    i += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    hamsters = hamsters[:i - 1] + 'B' + hamsters[i:]
                    i += 1
                else:
                    return -1
            else:
                i += 1

        return buckets