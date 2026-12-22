class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for ch in s :
            freq[ch]=freq.get(ch,0)+1
        frequenicies=list(freq.values())
        frequenicies.sort()
        extra=len(frequenicies)- k
        deletions=0
        for i in range(extra):
            deletions += frequenicies[i]
        return deletions
        