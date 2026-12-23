""" 题目描述
考虑数轴上的 n 条线段，其中第 i 条线段的左端点为 l 
i
​
 ，右端点为 r 
i
​
 。您需要将每条线段涂上 k 种颜色中的一种，使得任意两条具有相同颜色的线段都没有重合。

求给线段涂色的方案数。

称第 i 条线段和第 j 条线段有重合，若存在一个实数 x 同时满足 l 
i
​
 ≤x≤r 
i
​
  且 l 
j
​
 ≤x≤r 
j
​
 。

称两种涂色方案是不同的，若存在一条线段在两种方案中被涂上了不同的颜色。

输入格式
有多组测试数据。第一行输入一个整数 T 表示测试数据组数。对于每组测试数据：

第一行输入两个整数 n 和 k（1≤n≤5×10 
5
 ，1≤k≤10 
9
 ）表示线段的数量和颜色的数量。

对于接下来的 n 行，第 i 行输入两个整数 l 
i
​
  和 r 
i
​
 （1≤l 
i
​
 ≤r 
i
​
 ≤10 
9
 ）表示第 i 条线段的左右端点。

保证所有数据 n 之和不超过 5×10 
5
 。

输出格式
每组数据输出一行一个整数表示答案。由于答案可能很大，请将答案对 998244353 取模后输出。

输入输出样例
输入 #1复制

2
4 3
4 7
3 4
5 8
1 3
2 1000
100 200
300 400
输出 #1复制

24
1000000
说明/提示
令 c 
i
​
  表示第 i 条线段的颜色。

对于第一组样例数据，一种合法的涂色方案是令 c 
1
​
 =1，c 
2
​
 =3，c 
3
​
 =3 以及 c 
4
​
 =1。因为第 1 条和第 4 条线段没有重合，第 2 条和第 3 条线段也没有重合。

然而， c 
1
​
 =1，c 
2
​
 =2，c 
3
​
 =1 以及 c 
4
​
 =3 不是一种合法的方案。因为第 1 条和第 3 条线段互相重合，不能有一样的颜色。 """
import sys
from heapq import heappush,heappop
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
t = int(input())
MOD = 998244353
for _ in range(t):
    n,k = read()
    intervals = []
    for _ in range(n):
        l,r = read()
        intervals.append((l,r))
    intervals.sort()  # 元组先按左端点排序
    heap = []         # 保存还可能与后续线段相交的右端点
    ans = 1

    for left, right in intervals:
        # 闭区间共用端点也算相交，因此这里严格用 <
        while heap and heap[0] < left:
            heappop(heap)

        choices = k - len(heap)

        ans = ans * choices % MOD
        heappush(heap, right)
    print(ans)
