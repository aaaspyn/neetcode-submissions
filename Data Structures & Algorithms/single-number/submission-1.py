class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        note = 0

        for n in nums: 
            note ^= n 
        return note