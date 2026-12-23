""" 题目描述
这天，小明在搬砖。

他一共有 n 块砖，他发现第 i 砖的重量为 w 
i
​
 ，价值为 v 
i
​
 。他突然想从这些砖中选一些出来从下到上堆成一座塔，并且对于塔中的每一块砖来说，它上面所有砖的重量和不能超过它自身的价值。

他想知道这样堆成的塔的总价值（即塔中所有砖块的价值和）最大是多少。

输入格式
输入共 n+1 行, 第一行为一个正整数 n, 表示砖块的数量。

后面 n 行, 每行两个正整数 w 
i
​
 ,v 
i
​
  分别表示每块砖的重量和价值。

输出格式
一行，一个整数表示答案。

输入输出样例
输入 #1复制

5
4 4
1 1
5 2
5 5
4 3
输出 #1复制

10
说明/提示
【样例说明】

选择第 1、2、4 块砖，从上到下按照 2、1、4 的顺序堆成一座塔，总价值为 4+1+5=10。

【评测用例规模与约定】

对于 20% 的数据，保证 n≤10;

对于 100% 的数据，保证 n≤1000;w 
i
​
 ≤20;v 
i
​
 ≤20000 。

蓝桥杯 2022 国赛 B 组 J 题。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n = int(input())
items = []
for _ in range(n):
    weight,value = read()
    items.append((weight,value))


items.sort(key = lambda x:x[0] + x[1])
W= sum(w for w,v in items)
dp = [[-1]*(W+1)for _ in range(2)]
dp[0][0] = 0

#dp[i][s]表示考虑前i快砖块且总重量为s时所能获得的最大价值
for i in range(1,n+1):
    w,v = items[i-1]
    cur = i%2
    pre = 1 - cur
    for s in range(W+1):
        dp[cur][s] = dp[pre][s]
        if(0<= s- w <= v and dp[pre][s - w] != -1):
            dp[cur][s] = max(dp[pre][s-w]+v,dp[cur][s])
print(max(dp[n%2]))