""" 题目描述
我们给出了一个极其简单的排序算法。它看上去显然是错的，但我们证明了它事实上是对的。

Stanley P. Y. Fung. Is this the simplest (and most surprising) sorting algorithm ever? arXiv:2110.01111

在学习了 2021 国际大学生程序设计竞赛亚洲区域赛南京站的《Paimon Sorting》一题中奇怪的排序算法后，小青鱼想到了如下的一个问题。

给定序列 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
  表示一个 n 的排列，您需要将该排列按升序排序，为此可以执行以下操作至多 ⌊ 
2
n
​
 ⌋ 次：选择两个下标 l 和 r 满足 1≤l<r≤n 以及 a 
l
​
 >a 
r
​
 ，将 a 
l
​
 ,a 
l+1
​
 ,⋯,a 
r
​
  按升序进行排序。

请回忆：一个 n 的排列是一个长度为 n 的序列，每个从 1 到 n（含两端）的整数在其中都恰好出现一次。另外，⌊x⌋ 表示小于等于 x 的最大的整数。

输入格式
有多组测试数据。第一行输入一个整数 T 表示测试数据组数，对于每组测试数据：

第一行输入一个整数 n（1≤n≤100）表示排列的长度。

第二行输入 n 个不同的整数 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
 （1≤a 
i
​
 ≤n）表示给定的排列。

保证所有数据 n 之和不超过 10 
4
 。

输出格式
对于每组数据，首先输出一行一个整数 k（0≤k≤⌊ 
2
n
​
 ⌋）表示您执行的操作次数。接下来输出 k 行，其中第 i 行输出两个由单个空格分隔的整数 l 
i
​
  和 r 
i
​
 ，表示您为第 i 次操作选择的两个下标。

可以证明答案总是存在。如果有多种合法答案，您可以输出任意一种。

输入输出样例
输入 #1复制

3
6
2 3 4 6 5 1
5
1 2 3 4 5
3
2 3 1
输出 #1复制

2
3 6
1 3
0
1
1 3
说明/提示
对于第一组样例数据，在第 1 次操作后排列变为 {2,3,1,4,5,6}，在第 2 次操作后排列变为 {1,2,3,4,5,6}，此时排列是升序的。 
"""
#1 2 5 6 
#2 5 6 1 3 4 
#3 4 6 2 1 5 
import sys
input = sys.stdin.buffer.readline
t = int(input())
out = []
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    ops = []
    s = 0 # 值 s+1, s+2 应该在位置 s, s+1
    while s + 1 < n:
        if a[s] == s + 1 and a[s + 1] == s + 2:
            s += 2
            continue
        p1 = a.index(s + 1)
        p2 = a.index(s + 2)
        r = max(p1, p2)
        l = s if a[s] > a[r] else s + 1# 否则 s+1 已就位,从 s+1 开始排
        ops.append((l + 1, r + 1))
        a[l:r + 1] = sorted(a[l:r + 1])
        s += 2
    out.append(str(len(ops)))
    for l, r in ops:
        out.append(f"{l} {r}")
print("\n".join(out))
