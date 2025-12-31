#65-处理CSV格式数据

#用户输入一个CSV文件名，去掉文件内容中的逗号，然后蒋结果输出到屏幕上。
#注意，CSV文件编码为UTF-8格式。
'''
输入: 请输入文件名:c.csv
输出:
1 2 3
'''
# 打开文件
strFileName=input("请输入文件名:")

try:
  fo=open(strFileName,'r',encoding='UTF-8')
  ls=[]
  for line in fo:
      line=line.replace("\n",'')
      ls=line.split(',')
      lns=""
      for s in ls:
          lns+="{}\t".format(s)
      print(lns)
  fo.close()
except:
    print("文件名错误")
