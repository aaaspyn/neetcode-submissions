class Solution:
    def countBits(self, n: int) -> List[int]:
        note = []

        for i in range(n+1):
            num = i 
            count = 0
            while num > 0:
                count += num % 2
                num //= 2 
            note.append(count) 
        return note