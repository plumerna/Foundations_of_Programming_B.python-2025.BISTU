#70-求a+aa+aaa+aaaa之和

#用户输入a，打印a+aa+aaa+aaaa之和
'''
输入: Please input a:9
输出: 11106
'''
a=input("Please input a:")
b=int(a)
n1=b
n2=n1*10+b
n3=n2*10+b
n4=n3*10+b
print(n1+n2+n3+n4)
