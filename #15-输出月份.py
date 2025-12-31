#15-输出月份

#用户给定月份，输出该月英文简写。
'''
输入： 输入月份：3
输出： Mar
'''
months='JanFebMarAprMayJunJulAugSepOctNovDec'
n=input("输入月份：")
pos=(int(n)-1)*3
print(months[pos:pos+3])
