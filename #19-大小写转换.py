#19-大小写转换

#给定字符串s, 将s中的大写字母转换成小写，小写字母变为大写字母，其它字符不变。
#例如s=‘abc123ABC’，转换后结果为ABC123abc
#用户可以直接使用变量s，s的值由系统指定。
'''
输入： （s=‘abc123ABC’）
输出： ABC123abc
'''
low2Up=ord("A")-ord("a")
for a in s:
    if ord("a") <= ord(a) <= ord("z"):
        print(chr(ord(a)+low2Up),end='')
    elif ord("A") <= ord(a) <= ord("Z"):
            print(chr(ord(a) - low2Up),end='')
    else:
        print(a,end='')
