class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        
        if len(hand) % groupSize != 0:
            return False

        
        # idea here is to sort and then take out groups from the beginning because every element has to be in a group. And the min number has only one possible group it could be organized into. Therefore we can greedily figure out in nlogn time true or false.

        # hand_s = sorted(hand)

        # either hash all numbers, or keep a list of arrays 
        
        # pop individually start from the bottom everytime
        
        # using a cache is easier

        hand_c = {k:hand.count(k) for k in set(hand)}
        hand_s = sorted(list(set(hand)))

        for start in hand_s:

            if start not in hand_c or hand_c[start] == 0:
                continue

            m = hand_c[start]
            # print(start, m, hand_c)

            for g in range(groupSize):
                # print(g+start)

                if g+start not in hand_c:
                    return False
                
                if hand_c[g+start] < m:
                    return False

                hand_c[g+start] -= m
            
            del hand_c[start]
        return True

