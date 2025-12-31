#48-回文素数
#回文素数是指，对一个整数n（n≥11）从左向右和从右向左读其结果值相同且是素数，即称n为回文素数。
#例如对于313来说，既是回文，又是素数。该数从左到右读是131，为素数；从右到左读仍然是131，同样是素数。
'''
输入: （无,系统自动测试palindrome_prime(500)，此时参数number为500）
输出: 11 101 131 151 181 191 313 353 373 383
'''
def is_prime(n):
    """
    判断n是否为素数
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    else:
        return True


def palindrome(n):
    """
    返回回文
    :param n:
    :return:
    """
    return str(n)[::-1]


def palindrome_prime(number):
    for i in range(11, number):  # 回文素数从11开始
        if str(i) == palindrome(i) and is_prime(i):
            print(i, end=' ')
