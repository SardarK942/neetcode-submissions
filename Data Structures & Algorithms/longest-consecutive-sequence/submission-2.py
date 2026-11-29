class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Main rule if x-1 is there - we do nothing
        # if x+1 is there we run the sequence count until depleted 
        # we need to remove duplicates first 

        nums_set = set(nums)
        maxSeq = 0

        for x in nums_set: 
            length = 1
            curr = x
            if x-1 in nums_set:
                continue
            while curr+1 in nums_set: 
                curr+=1
                length+=1
            maxSeq = max(length, maxSeq)

        return maxSeq

        #O(n) solutions 
        #O(n) space