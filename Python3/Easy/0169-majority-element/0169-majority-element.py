class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counter = {}
        for i,num in enumerate(nums):
            counter[num] = counter.get(num,0) + 1
            if counter[num] > len(nums) // 2:
                return num
            
        return max(counter, key=counter.get)