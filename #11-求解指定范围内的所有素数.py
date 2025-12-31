#11-求解指定范围内的所有素数

#用户输入一个正整数N，输出1-N（包含N）以内的所有素数。
'''
输入： 请输入N:10
输出： 2 3 5 7

输入： 请输入N:7
输出： 2 3 5 7
'''
n=input("请输入N:")
for i in range(2, int(n)+1):
      for j in range(2, i):
           if i % j == 0:
              break
      else:
            print(i,end=' ')
