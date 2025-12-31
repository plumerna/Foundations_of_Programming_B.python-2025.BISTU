#18-天天向上的力量2

#输入周数N，计算工作日提高1%，周末下降1%，经过N周后，能力值是多少（保留2位小数）
'''
输入： 请输入周数：2
输出： 向上5天向下2天的力量:1.06
'''
n=int(input("请输入周数:"))

dayup, dayfactor = 1.0, 0.01
for i in range(n*7):
    if i % 7 in [6, 0]:  # 周六周日
        dayup = dayup * (1 - dayfactor)
    else:
        dayup = dayup * (1 + dayfactor)

print("向上5天向下2天的力量:{:.2f}".format(dayup))
