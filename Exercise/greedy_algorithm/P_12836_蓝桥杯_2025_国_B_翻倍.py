""" 题目描述
给定 n 个正整数 A 
1
​
 ,A 
2
​
 ,…,A 
n
​
 ，每次操作可以选择任意一个数翻倍。

请输出让序列单调不下降，也就是每个数都不小于上一个数，最少需要操作多少次？

输入格式
输入的第一行包含一个正整数 n。

第二行包含 n 个正整数 A 
1
​
 ,A 
2
​
 ,…,A 
n
​
 。

输出格式
输出一个整数表示需要的最小操作次数。

输入输出样例
输入 #1复制

6
4 3 2 1 7 9
输出 #1复制

8
说明/提示
【样例说明】

可以将序列变为: 4,6,8,8,14,18，总计需要 0+1+2+3+1+1=8 次操作。

【评测用例规模与约定】

对于 20% 的评测用例，n≤10,A 
i
​
 ≤100。

对于 50% 的评测用例，n≤5000,A 
i
​
 <2 
32
 ，保证存在操作可以在所有 A 
i
​
  小于 2 
32
  的情况下满足题目要求。

对于 100% 的评测用例，1≤n≤2×10 
5
 ,1≤A 
i
​
 <2 
32
 。 """
import sys
input = sys.stdin.buffer.readline

n = int(input())
arr = list(map(int, input().split()))

ans = 0
prev_k = 0  # 上一个数累计翻倍的次数

for i in range(1, n):
    if arr[i] < arr[i - 1]:
        d = 0
        while (arr[i] << d) < arr[i - 1]:
            d += 1
        k = prev_k + d
    else:
        d = 0
        while (arr[i - 1] << (d + 1)) <= arr[i]:
            d += 1
        k = max(0, prev_k - d)
    ans += k
    prev_k = k

print(ans)