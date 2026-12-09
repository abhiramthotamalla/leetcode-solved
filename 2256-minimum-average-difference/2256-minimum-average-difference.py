
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        s = sum(nums)
        ps = 0
        resi = 0
        dif = float("inf")

        for i in range(n):
            ps += nums[i]

            left_avg = ps // (i + 1)

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (s - ps) // (n - i - 1)

            curr = abs(left_avg - right_avg)

            if curr < dif:
                dif = curr
                resi = i

        return resi
