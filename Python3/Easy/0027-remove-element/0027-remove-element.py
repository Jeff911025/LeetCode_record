class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        valid = []
        for i in range(len(nums)):
            if nums[i] != val:
                valid.append(nums[i])
        nums[:] = valid
        return len(valid)
