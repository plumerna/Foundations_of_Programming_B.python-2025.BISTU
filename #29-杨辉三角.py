#29-杨辉三角

#用户输入层数n，输出杨辉三角的前n层。
'''
输入: 请输入层数n:3
输出:
1
1 1
1 2 1
'''

n=eval(input("请输入层数n:"))
last = [] #记录上一层
print(1)
for i in range(1, n):
    current = [1]
    for j in range(0, len(last)-1):
        t = last[j] + last[j+1]
        current.append(t)
    current.append(1)
    print(' '.join(str(i) for i in current))
    last = current
