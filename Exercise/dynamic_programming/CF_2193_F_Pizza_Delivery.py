""" 题目描述
外卖员 YF 获得了最佳披萨外卖员 GR 的称号。但经理不喜欢他，于是给了他一个非常困难的任务。经理给了他 n 个房子的坐标 (x 
i
​
 ,y 
i
​
 )，他需要将披萨送到这些房子。他将按照以下方式配送披萨：

GR 披萨在点 (Ax,Ay) 被制作，YF 从这个点开始配送。
他可以从 (x,y) 移动到 (x+1,y)、(x,y+1) 或 (x,y−1) 这三个点中的任意一个。
在送完所有披萨后，他需要返回家中，即回到 (Bx,By)。
每次移动恰好需要一秒钟，交付披萨不用花时间（0 秒）。经理希望配送用时越短越好。你需要计算完成所有 GR 披萨配送的最短时间。保证一定可以完成所有披萨的配送。

输入格式
每个测试包含若干组测试数据。第一行包含一个整数 t（1≤t≤10 
4
 ）——测试数据的组数。接下来是每组测试数据。

每组测试的第一行包含五个整数 n、Ax、Ay、Bx、By（1≤n≤2⋅10 
5
 ，1≤Ax,Ay,Bx,By≤10 
9
 ），表示需要配送的房子数量及起点和终点的坐标。

第二行包含 n 个整数 x 
1
​
 ,x 
2
​
 ,…,x 
n
​
 （Ax<x 
i
​
 <Bx）。

第三行包含 n 个整数 y 
1
​
 ,y 
2
​
 ,…,y 
n
​
 （1≤y 
i
​
 ≤10 
9
 ）。

保证所有组测试中 n 的总和不超过 2⋅10 
5
 。

输出格式
对于每组测试数据，输出一个整数，占一行，表示完成披萨配送的最短时间。

输入输出样例
输入 #1复制

4
1 2 3 5 2
4
4
3 1 3 5 2
3 4 3
5 4 1
6 1 2 7 3
5 2 3 5 5 3
6 4 3 1 4 1
5 6 9 8 6
7 7 7 7 7
3 1 8 8 3
输出 #1复制

6
13
19
15
说明/提示
以第二组测试数据为例：

从 (Ax,Ay) 移动到 (x 
3
​
 ,y 
3
​
 ) 需 4 秒。
从 (x 
3
​
 ,y 
3
​
 ) 移动到 (x 
1
​
 ,y 
1
​
 ) 需 4 秒。
从 (x 
1
​
 ,y 
1
​
 ) 移动到 (x 
2
​
 ,y 
2
​
 ) 需 2 秒。
从 (x 
2
​
 ,y 
2
​
 ) 移动到 (Bx,By) 需 3 秒。
总耗时 4+4+2+3=13 秒。可以证明无法再更快完成配送。

由 ChatGPT 5 翻译 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
t = int(input())
for _ in range(t):
    n,startx,starty,endx,endy = read()
    x = list(read())
    y = list(read())
    pos = []
    for i in range(n):
        pos.append((x[i],y[i]))
    m = len(set(x))
    del x
    del y
    pos.sort()
    cur = -1
    x = []
    #外卖员必须依次经过起点所有披萨的点和终点
    pizza = [[]for _ in range(m)]
    for i in range(n):
        if x and x[-1] == pos[i][0]:
            pizza[cur].append(pos[i][1])
        else:
            cur += 1
            pizza[cur].append(pos[i][1])
            x.append(pos[i][0])
    for i in range(m):
        pizza[i] = [min(pizza[i]),max(pizza[i])]
    #dp[i][0]表示处理完前i个x坐标的所有比萨且最后停在该列最下面时所花费的最小时间
    #dp[i][1]则是最后停在该列最上面
    dp = [[float("inf")]*2 for _ in range(m)]
    w = pizza[0][1] - pizza[0][0]
    dp[0][0] = abs(x[0] - startx) + abs(starty - pizza[0][1]) + w
    dp[0][1] = abs(x[0] - startx) + abs(starty - pizza[0][0]) + w
    for i in range(1,m):
        w = pizza[i][1] - pizza[i][0]
        dp[i][0] = min(dp[i][0],dp[i-1][0]+abs(pizza[i-1][0]-pizza[i][1]), dp[i-1][1]+abs(pizza[i-1][1]-pizza[i][1])) + x[i]-x[i-1] + w
        dp[i][1] = min(dp[i][1],dp[i-1][0]+abs(pizza[i-1][0]-pizza[i][0]), dp[i-1][1]+abs(pizza[i-1][1]-pizza[i][0])) + x[i]-x[i-1] + w
    extra1 = abs(endx - x[-1]) + abs(pizza[-1][0] - endy)
    extra2 = abs(endx - x[-1]) + abs(pizza[-1][1] - endy)
    print(min(dp[m-1][0] + extra1,dp[m-1][1] + extra2))