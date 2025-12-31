#36-数字相加

#求s=a+aa+aaa+aaaa+aa…a的值，其中a是一个数字，例如2+22+222+2222+22222(此时共有5个数相加)。
'''
输入:
请输入数字a:2
请输入相加次数:5
输出: 结果是: 24690
'''
a=input('请输入数字a:')
n=int(input('请输入相加次数:'))
res=0
for i in range(n):
    res+=int(a)
    a+=a[0]
print('结果是:',res)
