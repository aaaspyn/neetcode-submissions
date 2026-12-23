class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        count = 0
        mj = None

        for n in nums: 
            if count == 0:
                mj = n 
            if n == mj:
                count += 1
            else: 
                n != mj
                count -= 1 
        return mj
        
        
