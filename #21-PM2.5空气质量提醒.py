#21-PM2.5空气质量提醒

#用户输入一个PM值，输出空气质量提醒。
'''
输入： 请输入PM2.5值:120
输出： 中度污染

输入： 请输入PM2.5值:250
输出： 严重污染
'''
PM=int(input("请输入PM2.5值:"))

if PM>=250:
    print("严重污染")
elif PM>=150:
    print("重度污染")
elif PM >= 115:
    print("中度污染")
elif PM >= 75:
    print("轻度污染")
elif PM >= 35:
    print("良")
else:
    print("优")
