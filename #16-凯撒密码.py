#16-凯撒密码

#凯撒密码是一种替换加密技术，将明文中的每个字母用字母表上向后（或向前）偏移K个字母进行替换，变成密文，k被称为密钥。
'''
输入：
请输入密钥:3
请输入明文：abc123XYZ
输出：def123ABC
'''
key=int(input("请输入密钥:"))
plainCode = input("请输入明文:")
for p in plainCode:
    if ord("a") <= ord(p) <= ord("z"):
        print(chr(ord("a") + (ord(p) - ord("a") + key) % 26), end='')
    elif ord("A") <= ord(p) <= ord("Z"):
            print(chr(ord("A") + (ord(p) - ord("A") + key) % 26), end='')
    else:
        print(p, end='')
