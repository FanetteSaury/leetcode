from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        j = len(nums) - 1
        while i < j:
            if nums[i] == val:
                if nums[j] != val:
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
                    j -= 1
                else:
                    j -= 1
            else:
                i += 1
        #print(nums)
        return i+1
# ======================== TESTS ===========================
def test1():
    s = Solution()
    return s.removeElement([3,2,2,3], 3)

def test2():
    s = Solution()
    return s.removeElement([0,1,2,2,3,0,4,2], 2)
def test3():
    s = Solution()
    return s.removeElement([1], 1)
def test4():
    s = Solution()
    return s.removeElement([], 42)
print(test1())
print(test2())
print(test3())
print(test4())
