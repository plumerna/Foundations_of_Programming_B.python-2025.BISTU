#23-身体质量指数BMI

#BMI的定义：BMI = 体重（kg）÷身高2（m2）
#用户输入身高和体重（用逗号隔开），输出BMI值。
'''
输入： 请输入身高(米)和体重(公斤)[逗号隔开]:1.6,80
输出: BMI值为:‘31.25’, 属于’肥胖’
'''
height, weight = eval(input("请输入身高(米)和体重(公斤)[逗号隔开]:"))
bmi = weight / pow(height, 2)


dom = ""
if bmi < 18.5:    # 我国卫生部标准
    dom = "偏瘦"
elif bmi < 24:    # 18.5 <= bmi < 24
    dom = "正常"
elif bmi < 28:    # 24 <= bmi < 28
    dom = "偏胖"
else:
    dom = "肥胖"
print("BMI值为:{:.2f}, 属于'{}'".format(bmi, dom))
