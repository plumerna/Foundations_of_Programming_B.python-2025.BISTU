#34-三数排序

#输入三个整数x,y,z，请把这三个数由小到大输出。
'''
输入:
请输入第0个数: 4
请输入第1个数: 2
请输入第2个数: 1
输出: 1 2 4
'''
data=[]
for i in range(3):
    x=int(input('请输入第%d个数: ' % i))
    data.append(x)


for i in sorted(data):
    print(i,end=' ')
