#35-判断素数

#定义一个函数isPrime(n)，该函数接收一个正整数n，如果n是素数，则返回1，否则返回0.
'''
输入: （无）
输出: 1或者0 （系统自动执行print(isPrime(n))，输出结果根据n不同而不同）
'''
def isPrime(n):
    for i in range(2,n):
        if n %i==0:
            return 0;# 不是素数
    else:
        return 1;# 是素数
