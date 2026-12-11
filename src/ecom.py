import random

def 税率调控(税率,国库):
    if 国库 < 500:
        税率=round(税率*1.1, 2)
    elif 国库 > 1000:
        税率=round(税率*0.9, 2)
    return max(0.05, min(税率, 0.3))

class 顾客:
    def __init__(self,心理价位,余额):
        self.心理价位 = 心理价位
        self.余额 = 余额
    def 购买(self,商品价格):
        if 商品价格 <= self.心理价位*1.5 and 商品价格 <= self.余额:
            self.余额 -= 商品价格
            return 1
        else:
            return 0


    def 领工资(self,工资):
        self.余额 += 工资

class 商家:
    def __init__(self,进货成本,库存上限,余额, 预期顾客):
        self.进货成本 = 进货成本
        self.库存上限 = 库存上限
        self.余额 = 余额
        self.库存量 = 库存上限*0.5
        self.预期顾客 = 预期顾客
    def 补货(self,补货量):
        if(self.余额 >= self.进货成本 * 补货量):
            self.余额 -= self.进货成本 * 补货量
            self.库存量 += 补货量
    def 卖出(self,卖出量,商品价格):
        self.余额 += 商品价格 * 卖出量
        self.库存量 -= 卖出量
    def 税收(self,税率):
        临时 = self.余额 * 税率
        self.余额 -= 临时
        return 临时
    def 定价(self, 今日价格, 今日购买量):
        弹性力度 = random.uniform(0.1, 0.3)
        if 今日购买量 > round(self.预期顾客):
            self.预期顾客+=1
            return round(今日价格*(1+弹性力度), 2)
        elif 今日购买量 < round(self.预期顾客):
            self.预期顾客-=1
            return round(今日价格*(1-弹性力度), 2)
        else:
            return round(今日价格*1.02, 2)