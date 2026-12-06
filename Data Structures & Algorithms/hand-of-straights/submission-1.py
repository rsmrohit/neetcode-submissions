from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False

        count = Counter(hand)
        for start in sorted(count):
            m = count[start]
            if m == 0:
                continue
            for card in range(start, start + groupSize):
                if count[card] < m:      # Counter returns 0 for missing keys
                    return False
                count[card] -= m
        return True