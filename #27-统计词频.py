#27-统计词频

#对于给定的字符串s，输出前5个高频词语。

#注意：

#    字符串中标点符号只包含“;,.?!”;
#    单词不区分大小写，"Youth"和"youth"视为同一个单词；
#    如果单词次数相同，则按字典排序。例如’of’和’the’都出现了3次，则’of’在前，'the’在后。
'''
s=“Youth is not a time of life; it is a state of mind; it is not a matter of rosy cheeks, red lips and supple knees; it is a matter of the will, a quality of the imagination, a vigor of the emotions; it is the freshness of the deep springs of life.”
of 8
a 6
is 5
the 5
it 4
'''
s=s.lower()
for i in ',.!?':
    s = s.replace(i, ' ')
words  = s.split()
counts = {}
for word in words:
    counts[word] = counts.get(word,0) + 1
items = list(counts.items())
items.sort(key=lambda x: (-x[1], x[0]))
for i in range(5):
    word, count = items[i]
    print ("{0:<10}{1:>5}".format(word, count))
