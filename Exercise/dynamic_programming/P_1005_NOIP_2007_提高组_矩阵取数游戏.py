""" 题目描述
帅帅经常跟同学玩一个矩阵取数游戏：对于一个给定的 n×m 的矩阵，矩阵中的每个元素 a 
i,j
​
  均为非负整数。游戏规则如下：

每次取数时须从每行各取走一个元素，共 n 个。经过 m 次后取完矩阵内所有元素。
每次取走的各个元素只能是该元素所在行的行首或行尾。
每次取数都有一个得分值，为每行取数的得分之和。每行取数的得分为被取走的元素值 ×2 
i
 ，其中 i 表示第 i 次取数（从 1 开始编号）。
游戏结束总得分为 m 次取数得分之和。
帅帅想请你帮忙写一个程序，对于任意矩阵，可以求出取数后的最大得分。

输入格式
输入文件包括 n+1 行。

第一行为两个用空格隔开的整数 n,m。

第 2∼n+1 行为 n×m 矩阵，其中每行有 m 个用单个空格隔开的非负整数。

输出格式
输出文件仅包含 1 行，为一个整数，即输入矩阵取数后的最大得分。

输入输出样例
输入 #1复制

2 3
1 2 3
3 4 2
输出 #1复制

82
说明/提示
【数据范围】

对于 60% 的数据，满足 1≤n,m≤30，答案不超过 10 
16
 。
对于 100% 的数据，满足 1≤n,m≤80，0≤a 
i,j
​
 ≤1000。

【题目来源】

NOIP 2007 提高第三题。 """
import sys
from copy import deepcopy
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n,m = read()
result = 0
for i in range(n):
    arr = list(read())
    #dp[l][r]表示我把[l,r]区间内的所有数字处理完之后能获得的最大收益
    dp = [[float("-inf")]*m for _ in range(m)]
    for i in range(m):
        dp[i][i] = arr[i]*2
    for length in range(2,m+1):
        for l in range(m - length + 1):
            r = l + length- 1
            dp[l][r] = max(arr[l] + dp[l + 1][r], arr[r] + dp[l][r - 1]) * 2
    result += dp[0][m-1]
print(result)



