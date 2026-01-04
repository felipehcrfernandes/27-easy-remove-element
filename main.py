class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        x = 0
        for i in range(len(nums)):
            if nums[x] == val:
                nums.append(nums[x])
                nums.remove(nums[x])
            else:
                x += 1
        return x


class Other:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k


S = Better()
nums = [3, 2, 1, 3]
val = 3
print(S.removeElement(nums, val))
print(nums)
