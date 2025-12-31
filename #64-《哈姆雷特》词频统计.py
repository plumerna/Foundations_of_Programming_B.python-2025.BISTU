#64-《哈姆雷特》词频统计

#《哈姆雷特》内容保存在hamlet.txt文件中，文件编码为UTF-8。统计该文件的英文词频，并从高到低输出前10个高频词语。
'''
输入: （无）
输出:
the 1138
其它略
'''
def getText():
    txt = open("hamlet.txt", "r").read()
    txt = txt.lower()
    for ch in '!"#$%&()*+,-./:;<=>?@[\\]^_‘{|}~':
        txt = txt.replace(ch, " ")   #将文本中特殊字符替换为空格
    return txt

hamletTxt = getText()
words  = hamletTxt.split()
counts = {}
for word in words:			
    counts[word] = counts.get(word,0) + 1
items = list(counts.items())
items.sort(key=lambda x: (-x[1], x[0]))
for i in range(10):
    word, count = items[i]
    print ("{0:<10}{1:>5}".format(word, count))
