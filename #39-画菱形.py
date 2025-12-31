#39-画菱形

#定义函数draw(num)，函数功能为打印菱形图案，菱形的层数由num控制。
'''
draw(4)输出的是下面的菱形：

    *
   ***
  *****
 *******
  *****
   ***
    *

draw(2)输出的是下面的菱形：

    *
   ***
    *

'''

def draw(num):
    for i in range(0, num ):
        print(' ' * (num - i), '*' * (i * 2 + 1))

    for n in range(num - 2, -1, -1):
        print(' ' * (num - n), '*' * (n * 2 + 1))
