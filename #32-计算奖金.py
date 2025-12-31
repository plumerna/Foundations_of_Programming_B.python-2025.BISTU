#32-计算奖金

#从键盘输入员工当月销售额，求应发放奖金总数（保留2位小数）。
'''
输入: 请输入销售额:10000
输出: 奖金为：1000.00
'''
profit = int(input('请输入销售额:'))
bonus = 0
thresholds = [100000, 100000, 200000, 200000, 400000]
rates = [0.1, 0.075, 0.05, 0.03, 0.015, 0.01]
for i in range(len(thresholds)):
    if profit <= thresholds[i]:
        bonus += profit * rates[i]
        profit = 0
        break
    else:
        bonus += thresholds[i] * rates[i]
        profit -= thresholds[i]
bonus += profit * rates[-1]
print("奖金为：{:.2f}".format(bonus))
