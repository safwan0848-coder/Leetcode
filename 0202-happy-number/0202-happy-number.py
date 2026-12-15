class Solution:
    def isHappy(self, n: int) -> bool:

        def extract(n):
            if n < 10:
                return [n]
            else:
                m = n % 10
                return extract(n // 10) + [m]

        seen = set()

        while n != 1:

            if n in seen:
                return False

            seen.add(n)

            digits = extract(n)

            total = 0

            for digit in digits:
                total += digit ** 2

            n = total

        return True