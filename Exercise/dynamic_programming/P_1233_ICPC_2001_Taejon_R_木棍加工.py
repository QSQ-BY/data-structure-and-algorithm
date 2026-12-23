""" 题目描述
一堆木头棍子共有 n 根，每根棍子的长度和宽度都是已知的。棍子可以被一台机器一个接一个地加工。机器处理一根棍子之前需要准备时间。准备时间是这样定义的：

第一根棍子的准备时间为 1 分钟。
如果刚处理完长度为 l，宽度为 w 的棍子，那么如果下一个棍子长度为 l 
i
​
 ，宽度为 w 
i
​
 ，并且满足 l≥l 
i
​
 、w≥w 
i
​
 ，这个棍子就不需要准备时间，否则需要 1 分钟的准备时间。
计算处理完 n 根棍子所需要的最短准备时间。比如，你有 5 根棍子，长度和宽度分别为 (4,9),(5,2),(2,1),(3,5),(1,4)，最短准备时间为 2（按 (4,9),(3,5),(1,4),(5,2),(2,1) 的次序进行加工）。

输入格式
第一行是一个整数 n（n≤5000）。

第二行是 2n 个整数，分别是 l 
1
​
 ,w 
1
​
 ,l 
2
​
 ,w 
2
​
 ,…,l 
n
​
 ,w 
n
​
 。l 和 w 的值均不超过 10000，相邻两数之间用空格分开。

输出格式
仅一行，一个整数，所需要的最短准备时间。

输入输出样例
输入 #1复制

5
4 9 5 2 2 1 3 5 1 4
输出 #1复制

2
说明/提示
对于 100% 的数据，1≤n≤5000，1≤l 
i
​
 ,w 
i
​
 ≤10 
4
 。 """
import sys
from copy import deepcopy
from bisect import bisect_left,bisect_right
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n = int(input())
data = list(read())
arr = []
for i in range(n):
    l,w = data[2*i],data[2*i + 1]
    arr.append((l,w))
del data
arr.sort()
arr.reverse()
new_arr = []
for i in range(n):
    new = arr[i][1]
    new_arr.append(new)
arr = deepcopy(new_arr)
del new_arr
#使用反链定理，按照第一个木棍进行排序之后，最后就是求解最长不下降子序列
#现在的问题就转化成了如何把arr用最小的下降子序列分割，于是就是最长不上升子序列
dp = []#dp[i]表示长度为i的最长不下降子序列的末尾最小值
for number in arr:
    index = bisect_left(dp,number)
    if(index >= len(dp)):
        dp.append(number)
    else:
        dp[index] = number

print(len(dp))