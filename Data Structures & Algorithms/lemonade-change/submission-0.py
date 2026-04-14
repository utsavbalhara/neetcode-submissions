class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        bill5 = 0
        bill10 = 0
        bill20 = 0

        for bill in bills:
            if bill == 5:
                bill5 += 1
            elif bill == 10 and bill5>0:
                bill10 += 1
                bill5 -= 1
            elif bill == 20 and bill10 > 0 and bill5 > 0:
                bill20 += 1
                bill10 -= 1
                bill5 -= 1
            elif bill == 20 and bill5 > 2:
                bill20 += 1
                bill5 -= 3
            else:
                return False
        return True


        