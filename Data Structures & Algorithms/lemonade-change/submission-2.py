class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five_dol = 0
        ten_dol = 0

        res = True
        for i in bills:
            if i == 5:
                five_dol+=1
            elif i == 10:
                ten_dol+=1
                if five_dol>0:
                    five_dol-=1
                else:
                    res = False
                    break
            elif i == 20:
                if ten_dol>0 and five_dol > 0:
                    ten_dol-=1
                    five_dol-=1
                    continue
                elif ten_dol == 0 and five_dol>=3:
                    five_dol-=3
                else:
                    res= False
                    break
        return res
