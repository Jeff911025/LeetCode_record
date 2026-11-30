class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        winner = None
        counter = 0
        for num in nums:
            if counter==0:
                winner = num
            if winner == num:
                counter+=1
            else:
                counter-=1
            
        return winner