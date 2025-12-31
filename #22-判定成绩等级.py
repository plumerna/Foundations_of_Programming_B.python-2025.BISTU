#22-判定成绩等级

#用户输入分数，输出对应的等级。
'''
输入： 请输入分数:30
输出： 不及格

输入： 请输入分数:75
输出： 中等
'''
score=int(input("请输入分数:"))

if score>=90:
    print("优秀")
elif score>=80:
    print("良好")
elif score >= 70:
    print("中等")
elif score >= 60:
    print("及格")
else:
    print("不及格")
