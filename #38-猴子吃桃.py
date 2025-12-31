#38-猴子吃桃

#用户输入第n天，计算第一天摘的桃子数量。
'''
输入: 请输入第n天:10
输出: 第一天摘了1534个桃子
'''
n=int(input("请输入第n天:"))
peach=1
for i in range(1,n):
    peach=(peach+1)*2

print('第一天摘了%d个桃子' % peach)
