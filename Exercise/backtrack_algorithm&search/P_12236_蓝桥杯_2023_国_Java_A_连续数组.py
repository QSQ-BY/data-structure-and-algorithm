""" 题目描述
小蓝对连续数组很感兴趣，对于一个长度为 N 的连续数组 nums，nums 中的元素取值范围为 1∼N，且 nums 中不存在重复元素，每两个相邻的数组元素 nums[i]、nums[i+1] 之间都存在关系(1≤i≤N−1)，且只可能是以下两种关系中的一种:

连续，此时 nums[i+1] 等于 nums[i]+1;
不连续，此时 nums[i+1] 不等于 nums[i]+1。
现在给出一个长度为 N 的数组中任意相邻的数组元素之间的关系，请问共有多少种满足条件的连续数组？

输入格式
输入的第一行包含一个整数 N 表示数组长度。

第二行包含 N−1 个整数，相邻的整数之间使用一个空格分隔，表示连续数组中相邻元素之间的关系，取值只能是 0 (表示不连续关系)或 1 (表示连续关系)。其中第 i (1≤i≤N−1)个整数表示 nums[i] 和 nums[i+1] 之间的关系。

输出格式
输出一行包含一个整数表示答案。

输入输出样例
输入 #1复制

5
0 0 1 1
输出 #1复制

3
说明/提示
样例说明
符合条件的连续数组有：[1,5,2,3,4]、[2,1,3,4,5]、[5,4,1,2,3]。

评测用例规模与约定
对于 30% 的评测用例，1≤N≤10；

对于所有评测用例，1≤N≤15。 """
import sys
from functools import cache
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

def solution1():
    n = int(input())
    arr = list(read())
    #0表示不连续,1表示连续
    suffix = [0]*n#suffix_one表示这个位置之后有多少个连续的1
    ans = 0
    for i in range(n-2,-1,-1):
        if(arr[i] == 1):
            suffix[i] = suffix[i+1] + 1
    #传入之前一个的值，传入现在的值
    @cache
    def dfs(pos,pre,state):
        if(pos == n):
            return 1
        count = 0
        temp = state
        connection = arr[pos-1]
        if(connection == 0):
            #如果上一个位置的数值与下一个位置不能连续
            temp &= ~(1<<pre)
            #如果但当前位置之后有i个连续的1
            #则最极限的情况就是 n-i.....n-2 n-1 n
            #所以当前位置所选择的值不能是n-i+1以及以上
            union = (1<<(n-suffix[pos])) - 1
            temp = temp&union
            while(temp):
                lowbit = temp&(-temp)
                next_state = state^lowbit
                temp ^= lowbit
                number = lowbit.bit_length()
                count += dfs(pos+1,number,next_state)

        elif(connection == 1):
            #如果上一个位置的数值与下一个位置必须连续
            if(pre == n or not (state & (1<<pre))):
                return 0
            else:
                return dfs(pos+1,pre+1,temp^(1<<pre))
        return count

    #先选择第一个数，再从第二个位置开始判断相邻关系
    for first in range(1,n+1):
        ans += dfs(1,first,((1<<n) - 1) ^ (1<<(first-1)))
    print(ans)

solution1()
