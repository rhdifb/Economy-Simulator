import random

# 你最开始的、最纯粹的定价函数
def prc(今日价格,今日购买量,昨天购买量):
    弹性力度 = random.uniform(0.1, 0.3)
    if 昨天购买量 > 今日购买量:
        return round(今日价格*(1-弹性力度), 2)
    elif 昨天购买量 < 今日购买量:
        return round(今日价格*(1+弹性力度), 2)
    else:
        return 今日价格

class 顾客:
    def __init__(self,心理价位,余额,工资):
        self.心理价位 = 心理价位
        self.余额 = 余额
        self.工资 = 工资
    def 购买(self,商品价格):
        if 商品价格 <= self.心理价位*1.5 and 商品价格 <= self.余额:
            self.余额 -= 商品价格
            return 1
        else:
            return 0
    def 领工资(self):
        self.余额 += self.工资