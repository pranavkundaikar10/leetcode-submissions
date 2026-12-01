class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        res = None

        for num in nums:
            if num == res:
                count += 1
            else:
                count -= 1
                if count < 0:
                    res = num
                    count = 0
        return res