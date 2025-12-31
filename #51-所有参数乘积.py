#51-所有参数乘积

#定义一个函数，函数名为multi，该函数参数个数不限，函数功能为计算并打印所有参数的乘积。
'''
输入: 无，系统自动调用multi(1,2,3)
输出: 结果为:6
'''
def multi(*a):
    result=1
    for i in a:
        result*=i
    print("结果为:%d" % result)
