#69-逐行输出文件内容

#用户输入一个文本文件名，逐行显示该文件内容，注意，文本文件编码为UTF-8格式。
'''
输入: test.txt
输出:
读取的数据为：hello
读取的数据为：world
'''
# 打开文件
strFileName=input("请输入文件名:")

try:
    fo = open(strFileName, "rt")

    for line in fo.readlines():                          #依次读取每行  
        line = line.strip()                             #去掉每行头尾空白  
        print("读取的数据为: %s" % (line))
 
    # 关闭文件
    fo.close()
    
except:
    print("文件名错误")
