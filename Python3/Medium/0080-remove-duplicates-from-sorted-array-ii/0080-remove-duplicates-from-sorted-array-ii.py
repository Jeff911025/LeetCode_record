class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        pop_flg = 0
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                if pop_flg == 1:
                    pass
                else:
                    k+=1
                    nums[k]=nums[i]
                    pop_flg += 1
            else:
                k+=1
                nums[k]=nums[i]
                pop_flg = 0
        return k+1
            