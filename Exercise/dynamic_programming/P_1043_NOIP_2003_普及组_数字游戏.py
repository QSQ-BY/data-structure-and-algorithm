""" 题目描述
丁丁最近沉迷于一个数字游戏之中。这个游戏看似简单，但丁丁在研究了许多天之后却发觉原来在简单的规则下想要赢得这个游戏并不那么容易。游戏是这样的，在你面前有一圈整数（一共 n 个），你要按顺序将其分为 m 个部分，各部分内的数字相加，相加所得的 m 个结果对 10 取模后再相乘，最终得到一个数 k。游戏的要求是使你所得的 k 最大或者最小。

例如，对于下面这圈数字（n=4，m=2）：



要求最小值时，((2−1)mod10)×((4+3)mod10)=1×7=7，要求最大值时，为 ((2+4+3)mod10)×(−1mod10)=9×9=81。特别值得注意的是，无论是负数还是正数，对 10 取模的结果均为非负值。

丁丁请你编写程序帮他赢得这个游戏。

输入格式
输入文件第一行有两个整数，n（1≤n≤50）和 m（1≤m≤9）。以下 n 行每行有个整数，其绝对值 ≤10 
4
 ，按顺序给出圈中的数字，首尾相接。

输出格式
输出文件有 2 行，各包含 1 个非负整数。第 1 行是按题目要求对 10 取模后得到的最小值，第 2 行是按题目要求对 10 取模后得到的最大值。

输入输出样例
输入 #1复制

4 2
4
3
-1
2
输出 #1复制

7
81
说明/提示
【题目来源】

NOIP 2003 普及组第二题 """
import sys
from itertools import accumulate
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n,m = read()
arr = []
for _ in range(n):
    number = int(input())
    arr.append(number)
arr = arr+arr#两倍区间把环形变成线性
n *= 2
prefix = [0,*accumulate(arr)]
#dp[i][j][k]把[i，j]区间分成m段所能获得的乘积最大值
dp = [[[float("-inf")]*(m+1)for _ in range(n+1)]for _ in range(n+1)]
N = n//2
for i in range(1,n+1):
    for j in range(i,min(n,i+N - 1)+1):
        dp[i][j][1] = (prefix[j] - prefix[i-1])%10

for k in range(2,m+1):
    for i in range(1,n+1):
        for j in range(i+k-1,min(n,i+N-1)+1):
            for p in range(i+k-2,j):
                dp[i][j][k] = max(dp[i][j][k],dp[i][p][k-1]*((prefix[j] - prefix[p])%10))
max_ans = max(dp[i][i+N-1][m] for i in range(1,N+1))

dp = [[[float("inf")]*(m+1)for _ in range(n+1)]for _ in range(n+1)]
N = n//2
for i in range(1,n+1):
    for j in range(i,min(n,i+N - 1)+1):
        dp[i][j][1] = (prefix[j] - prefix[i-1])%10

for k in range(2,m+1):
    for i in range(1,n+1):
        for j in range(i+k-1,min(n,i+N-1)+1):
            for p in range(i+k-2,j):
                dp[i][j][k] = min(dp[i][j][k],dp[i][p][k-1]*((prefix[j] - prefix[p])%10))
min_ans = min(dp[i][i+N-1][m] for i in range(1,N+1))

print(min_ans)
print(max_ans)