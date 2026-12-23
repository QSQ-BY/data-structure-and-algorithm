""" 题目描述
小蓝种了一排甘蔗，甘蔗共 n 根，第 i 根甘蔗的高度为 a 
i
​
 。小蓝想砍一些甘蔗下来品尝，但是他有强迫症，不希望甘蔗的高度显得乱糟糟的。具体来说，他给出了一个大小为 m 的整数集合 B={b 
1
​
 ,b 
2
​
 ,⋯,b 
m
​
 }，他希望在砍完甘蔗后，任意两根相邻的甘蔗之间的高度差 ∣a 
i
​
 −a 
i+1
​
 ∣ 都要在这个集合 B 中。小蓝想知道他最少需要砍多少根甘蔗（对于高度为 h 的甘蔗，他可以将其砍成 x 高度的甘蔗，x∈{0,1,2,⋯,h−1}）。

输入格式
输入的第一行包含两个正整数 n,m，用一个空格分隔。

第二行包含 n 个正整数 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
 ，相邻整数之间使用一个空格分隔。

第三行包含 m 个正整数 b 
1
​
 ,b 
2
​
 ,⋯,b 
m
​
 ，相邻整数之间使用一个空格分隔。

输出格式
输出一行包含一个整数表示答案。如果不能满足条件，输出 −1。

输入输出样例
输入 #1复制

6 3
6 7 3 4 9 12
2 3 5
输出 #1复制

2
输入 #2复制

2 1
4 5
6
输出 #2复制

-1
说明/提示
样例说明 1
其中一种方案：将 a 
2
​
  砍为 3，再将 a 
3
​
  砍为 1。

评测用例规模与约定
对于 40% 的评测用例，1≤n,m≤8；
对于所有评测用例，1≤n,m≤500，1≤a 
i
​
 ≤1000，0≤b 
i
​
 ≤1000。 """
import sys

input = sys.stdin.buffer.readline

def read():
    return map(int,input().split())
n,m = read()
a = list(read())
b = set(read())
#dp[i][h]表示考虑前i个且最后一个高度为h的时候最小的操作次数
limit = max(a)
inf = float("inf")
dp = [[inf]*(limit+1) for _ in range(n+1)]
for h in range(a[0]+1):
    dp[1][h] = int(h != a[0])

for i in range(2,n+1):
    cur = a[i-1]
    for h in range(cur+1):
        best = inf
        for d in b:
            pre = h-d
            if 0 <= pre:
                best = min(best, dp[i-1][pre])
            pre = h+d
            if pre <= limit:
                best = min(best, dp[i-1][pre])
        dp[i][h] = best + int(h != cur)

ans = min(dp[n])
print(-1 if ans == inf else ans)
