class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # 2, 3, 2, 34, 2, 12/ val = 2 / k= 같지 않은 것의 수
        k = 0 

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
                    
        
                