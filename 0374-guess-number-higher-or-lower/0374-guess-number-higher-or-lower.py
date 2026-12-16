class Solution:
    def guessNumber(self, n: int) -> int:
        low, high = 1, n

        while low <= high:
            mid = low + (high - low) // 2
            res = guess(mid)

            if res == 0:
                return mid
            elif res == -1:      # mid is higher than pick
                high = mid - 1
            else:                # res == 1, mid is lower than pick
                low = mid + 1

        return -1
