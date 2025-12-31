#33-计算第几天

#给定某年某月某日，判断该日期是这一年的第几天。
#简单起见，年月日分别输入即可。
'''
输入:
请输入年:2000
请输入月:1
请输入日:1
输出: 2000年的第1天
'''
def isLeapYear(y):
    return (y%400==0 or (y%4==0 and y%100!=0))

DofM=[0,31,28,31,30,31,30,31,31,30,31,30]
res=0
year=int(input('请输入年:'))
month=int(input('请输入月:'))
day=int(input('请输入日:'))
if isLeapYear(year):
    DofM[2]+=1
for i in range(month):
    res+=DofM[i]
print("{}年的第{}天".format(year,res+day))
