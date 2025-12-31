#6-计算1!+2!+...+N!

#用户输入一个正整数N，计算1!+2!+…+N!
'''
输入：请输入正整数N:3
输出：结果为: 9
'''
n=int(input("请输入正整数N:"))
sum=0
temp=1
for i in range(1,n+1):
    temp*=i
    sum+=temp
print("结果为:",sum)
