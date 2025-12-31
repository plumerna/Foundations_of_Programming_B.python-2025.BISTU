#25-使用递归计算阶乘

#用户输入一个数字，使用函数递归计算阶乘。
'''
输入： 请输入数字:5
输出： 结果为120
'''
n = eval(input("请输入数字:"))

#---begin---
def fact(n: int):
    if n == 0:
        return 1
    else:
        return n * fact(n - 1)
#---end---

print("结果为{}".format(fact(n)))
