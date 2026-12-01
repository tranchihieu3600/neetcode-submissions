class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0  # Biến đếm số lượng phần tử khác val, đồng thời là vị trí ghi đè
        i = 0
        while(i < len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
            i += 1
        return k