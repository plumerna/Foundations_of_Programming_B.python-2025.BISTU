#31-数字组合

#s是由不重复字母组成的字符串，字符个数大于等于3，例如s=‘abc’。
#问能组成哪些互不相同且无重复字母的三位字符串？要求三位字符串字母均来自于s，且按照字典顺序排序。
#例如对于s=‘abc’，互不相同且无重复的三位字符串为：abc acb bac bca cab cba
#
#    用户可以直接使用s，s的值由系统指定。
#    输出必须按照字典顺序排序

'''
输入: (系统指定s=‘abc’)
输出: 结果为abc acb bac bca cab cba
'''
def generate_three_letter_combinations_manual(s):       #实现三位字符串的生成
    if len(s) < 3:
        raise ValueError("字符串长度必须大于等于3")
    
    result = []
    n = len(s)
    
    # 三层循环生成所有排列
    for i in range(n):
        for j in range(n):
            for k in range(n):
                # 确保三个位置都不相同
                if i != j and i != k and j != k:
                    combination = s[i] + s[j] + s[k]
                    result.append(combination)
    
    # 按字典顺序排序
    result.sort()
    return result

combinations = generate_three_letter_combinations_manual(s)
print(' '.join(combinations))
