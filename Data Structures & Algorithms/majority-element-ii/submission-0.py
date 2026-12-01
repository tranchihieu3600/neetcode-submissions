class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        count = {}
        for num in nums:
            if num not in count:
                count[num] = 1
            else:
                count[num] += 1

        threshold = len(nums) / 3
        ans = []
        for num, freq in count.items():
            if freq > threshold:
                ans.append(num)
        return ans