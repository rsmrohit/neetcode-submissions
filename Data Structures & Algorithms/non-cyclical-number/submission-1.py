from collections import defaultdict

class Solution:
    def isHappy(self, n: int) -> bool:
        
        cache = defaultdict(bool)

        while True:
            # print(n, cache)

            if cache[n] == True:
                return False

            if n == 1:
                return True

            cache[n] = True

            n_s = str(n)
            total = 0
            for digit_s in n_s:
                digit = int(digit_s)

                total += digit ** 2
            
            n = total