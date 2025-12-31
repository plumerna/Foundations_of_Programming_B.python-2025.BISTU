#24-统计不同字符个数

#用户从键盘上输入一行字符串，统计其中字母、数字、空格的个数。
'''
输入： 请输入字符串:abc 123 ABC
输出： 字母个数：6，数字个数：3，空格个数：2
'''
s = input("请输入字符串:")
char_count = 0
num_count = 0
space_count = 0

for i in s:
    if ord('A') <= ord(i) <= ord('Z') or ord('a') <= ord(i) <= ord('z'):
        char_count += 1
    elif ord('0') <= ord(i) <= ord('9'):
        num_count += 1
    elif i == ' ':
        space_count += 1
print("字母个数：{}，数字个数：{}，空格个数：{}".format(char_count, num_count, space_count))
