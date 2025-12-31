#37-高空抛物

#假设球的初始位置位于n米高度，将其自由落下，每次落地后反跳回原高度的一半。求它在第m次落地时，共经过多少米？（结果保留2位小数）
'''
输入:
输入高度n:100
输入次数m:3
输出: 共经过250米
'''
n = int(input('输入高度n:'))
m = int(input('输入次数m:'))
total = 0.0
height = 0.0
for i in range(m):
    if i == 0:
        total = n
        height = n
    else:
        total += height
        height /= 2

print('共经过%.2f米' % total)
