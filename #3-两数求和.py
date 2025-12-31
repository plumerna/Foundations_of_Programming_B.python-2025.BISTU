#3-两数求和

#用户输入两个用逗号隔开的数，然后输出这两个数的和。如果用户输入错误，则报错。
'''
输入： 2,3
输出： 5

输入： a,3
输出： 错误
'''

try:
    a,b=input().split(',')
    c=int(a)
    d=int(b)
    print(c+d)
except:
    print("错误")
