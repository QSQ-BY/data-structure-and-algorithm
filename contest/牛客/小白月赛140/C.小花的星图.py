""" 链接：https://ac.nowcoder.com/acm/contest/144649/C
来源：牛客网

题目描述 
星图有 
𝑛
n 个顶点，编号从 
1
1 到 
𝑛
n，初始没有边。你需要添加恰好 
𝑚
m 条无向边，使星图满足以下条件：
∙
 
∙不存在自环或重边，即每条边连接两个不同顶点，任意两个顶点之间至多有一条边；
∙
 
∙恰好有 
𝑘
k 个连通块。

请你构造一张符合要求的星图，使得存在路径相连的顶点对 
(
𝑢
,
𝑣
)
 
(
1
≤
𝑢
<
𝑣
≤
𝑛
)
(u,v) (1≤u<v≤n) 的数量尽可能多。若无法构造，请输出 
−
1
−1。

【名词解释】
连通块：也称连通分量，满足，
∙
 
∙是原图的一个子图；
∙
 
∙连通块内的任意两个顶点之间都存在路径相连，且路径上的点也在连通块内；
∙
 
∙是极大的，即不能再通过添加原图中的其他顶点而依旧保持连通性；
单独的点也构成一个连通块。连通块的大小即为连通块中顶点的数量。
输入描述:
每个测试文件均包含多组测试数据。第一行输入一个整数 
𝑇
(
1
≤
𝑇
≤
1000
)
T(1≤T≤1000) 代表数据组数，每组测试数据描述如下：

第一行输入三个整数 
𝑛
,
𝑚
,
𝑘
(
1
≤
𝑘
≤
𝑛
≤
1000
;
 
1
≤
𝑚
≤
1
0
6
)
n,m,k(1≤k≤n≤1000;1≤m≤10 
6
 )，表示顶点数、需要添加的边数、要求的连通块数。

除此之外，保证单个测试文件的 
𝑛
n 之和不超过 
1000
1000。
输出描述:
对于每组测试数据，新起一行。

若无解，请输出 
−
1
−1；否则，请参考下方格式输出：
∙
 
∙输出 
𝑚
m 行，第 
𝑖
i 行输出两个整数 
𝑢
𝑖
,
𝑣
𝑖
(
1
≤
𝑢
𝑖
,
𝑣
𝑖
≤
𝑛
;
 
𝑢
𝑖
≠
𝑣
𝑖
)
u 
i
​
 ,v 
i
​
 (1≤u 
i
​
 ,v 
i
​
 ≤n;u 
i
​
  

​
 =v 
i
​
 )，表示第 
𝑖
i 条无向边连接顶点 
𝑢
𝑖
,
𝑣
𝑖
u 
i
​
 ,v 
i
​
 。

如果存在多个解决方案，您可以输出任意一个，系统会自动判定是否正确。注意，自测运行功能可能因此返回错误结果，请自行检查答案正确性。
示例1
输入
复制
4
1 1 1
5 3 2
11 451 4
4 6 1
输出
复制
-1
1 3
1 5
4 3
-1
1 2
1 3
1 4
2 3
2 4
3 4 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

t = int(input())
for _ in range(t):
    n,m,k = read()#顶点数，需要添加的边数，需要达成的连通块数
    #保留k-1个孤立点，剩下n-k+1个点组成一个大连通块
    if(m > (n-k+1)*(n-k)//2):
        print(-1)
        continue
    #连通块越集中，能够相互到达的顶点对就越多
    cnt,remain = 1,n-k
    #最少需要这么多的边
    if(n-k > m):
        print(-1)
        continue
    groups = []
    index = 1
    for i in range(k):
        cur = []
        start = (i-1)*cnt + 1
        count = cnt if(i != k-1) else cnt+remain
        for i in range(count):
            cur.append(index)
            index += 1
        groups.append(cur)
    #for row in groups:
    #    print(*row)
    ans = []
    require = m#现在还需要链接多少条边
    for i in range(k):
        cur = groups[i]#先处理当前连通块
        #先把当前连通块连成星形，保证内部连通
        for j in range(1,len(cur)):
            ans.append((cur[0],cur[j]))
            require -= 1
        #剩余的边只连接叶子，不会出现重边
        for j in range(1,len(cur)):
            if(require == 0):
                break
            for v in range(j+1,len(cur)):
                if(require == 0):
                    break
                ans.append((cur[j],cur[v]))
                require -= 1
    for u,v in ans:
        print(u,v)
