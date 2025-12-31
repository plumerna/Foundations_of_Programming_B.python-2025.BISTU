#5-整数序列求和

#用户输入一个正整数N，计算1+2+3+…+N。
'''
输入： 请输入正整数N:3
输出： 结果为: 6
'''
n=int(input("请输入正整数N:"))
sum=0
for i in range(n):
 sum+=i+1
print("结果为:",sum)
