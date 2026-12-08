import ecom
import random

顾客列表=[]
今日价格 = float(input("请输入今日价格(建议3~5)："))
昨日购买量 = (int(input("请输入昨日购买量：")))
客户数 = int(input("请输入顾客数量:"))
模拟天数 = int(input("请输入模拟天数:"))
初始库存 = int(input("请输入库存量:"))
库存=初始库存

for i in range(客户数):
    顾客列表.append(ecom.顾客(心理价位=random.randint(2, 5),余额=random.uniform(今日价格*10, 今日价格*20),工资=random.uniform(今日价格*5, 今日价格*10)))

for i in range(模拟天数):
    

    今日购买量 = 0
    if (i+1) % 30 == 0:
        for j in range(客户数):
            顾客列表[j].领工资()  
        print("工资已发放")
        
    for j in range(客户数):
        if 库存 >= 1 :
            zj = 顾客列表[j].购买(商品价格=今日价格)
            库存 -= zj
            今日购买量 += zj
        
    今日价格 = ecom.prc(今日价格, 今日购买量, 昨日购买量)
    昨日购买量 = 今日购买量
    print(f"第{i+1}天,",f"今日价格：{今日价格}",f"今日购买量：{今日购买量}")
    if 库存 <= int(初始库存*0.05):
            库存+= int(初始库存*0.5)
input("\n模拟结束，请按回车键退出...")
