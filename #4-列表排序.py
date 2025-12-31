#4-列表排序

#给定一个列表，请排序。
'''
输入： 1 2 3 4 5
输出： 1 2 3 4 5

输入： 4 5 2 5 9
输出： 2 4 5 5 9
'''
try:
    a=input().split()
    b=list(map(int,a))
    b.sort()
    print(' '.join(str(i) for i in b))
except:
    print("错误")
