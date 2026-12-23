""" 题目描述
小 z 爱玩洛克王国，尤其喜欢和别的玩家进行精灵对战。

现在有 n 种精灵，编号为 1 到 n。精灵之间存在克制关系。对于每种精灵，它最多被 k 种精灵克制。

当小 z 的精灵 A 与对手的精灵 B 对战时，结果如下：

若 A 克制 B，且 B 不克制 A，则 B 被击倒，A 继续战斗；
若 B 克制 A，且 A 不克制 B，则 A 被击倒，B 继续战斗；
若 A 与 B 之间不存在任何克制关系，则二者同归于尽；
若 A 与 B 互相克制，则小 z 可以通过高超的博弈技巧击败对手的精灵，即 B 被击倒，A 继续战斗。
小 z 已经提前知道了对手的精灵出战顺序，这是一个长度为 m 的序列，序列中可以出现重复的精灵。

小 z 需要合理安排自己的精灵出战顺序来击败对手的所有精灵。对战过程中，当前精灵没有被击倒时，不能更换精灵；只有当前精灵被击倒或同归于尽后，小 z 才能派出新的精灵。小 z 可以多次派出同一种精灵。

派出一只精灵需要花费 1 的代价。请你求出小 z 击败对手所有精灵所需的最小总花费。

输入格式
第一行包含三个整数 n,m,k（1≤n,m≤10 
5
 ,1≤k≤30），分别表示精灵种类数、对手精灵出战序列长度，以及每种精灵最多被克制的精灵种类数。

接下来 n 行，第 i 行首先包含一个整数 s 
i
​
 （0≤s 
i
​
 ≤k），表示克制第 i 种精灵的精灵种类数；随后包含 s 
i
​
  个整数 x 
i,1
​
 ,x 
i,2
​
 ,…,x 
i,s 
i
​
 
​
 （1≤x 
i,j
​
 ≤n,x 
i,j
​
 

=i），表示克制第 i 种精灵的精灵编号。

最后一行包含 m 个整数 a 
1
​
 ,a 
2
​
 ,…,a 
m
​
 （1≤a 
i
​
 ≤n），表示对手的精灵出战序列。

输入保证每一行克制关系中的精灵编号互不相同，且不会出现自克制关系。

输出格式
输出一行一个整数，表示小 z 击败对手所有精灵所需的最小总花费。

输入输出样例
输入 #1复制

3 4 2
1 2
2 3 1
1 1
2 2 2 1
输出 #1复制

1 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
#精灵种类数，队首出战精灵序列长度，最大的被克制种类数
n,m,k = read()

def solution1():
    g = [0]*(n+1)
    for i in range(1,n+1):
        a = list(read())
        for j in range(1,len(a)):
            number = a[j]
            g[i] ^= (1<<number)
    #g[i]表示i号被哪些精灵克制的总集合
    arr = list(read())#对手的出战精灵序列
    s1 = (1<<(n+1)) - 1
    for i in arr:
        s1 &= g[i]
    if(s1 != 0):#说明存在某个精灵可以直接打败所有对手的精灵
        print(1)
        sys.exit()
    #dp[i][j]表示考虑前i个精灵，
    #并且最后的已经精灵使用精灵j进行战斗所消耗的最小金币数量
    dp = [[float("inf")]*(n+1)for _ in range(2)]
    dp[0][0] = 0
    for i in range(m):
        b = arr[i]
        cur = i%2
        next = 1 - cur
        dp[next] = [float("inf")]*(n+1)
        for j in range(1,n+1):
            win = (g[b] >> j)&1
            lose = (g[j] >> b)&1
            if(not win and lose):
                dp[cur][0] = min(dp[cur][0],dp[cur][j])
        for j in range(1,n+1):
            cost = min(dp[cur][j],dp[cur][0] + 1)
            win = (g[b]>>j) & 1
            lose = (g[j] >> b)&1
            if(win):
                dp[next][j] = min(dp[next][j],cost)
            elif(not lose):
                dp[next][0] = min(dp[next][0],cost)
    print(min(dp[m%2]))

def solution2():
    g = [set()for _ in range(n+1)]
    for i in range(1,n+1):
        a = list(read())
        g[i] = set(a[1:])
    #g[i]表示i号被哪些精灵克制的集合
    arr = list(read())
    dp = [[float("inf")]*(n+1)for _ in range(2)]
    #记录每一层可能存活的精灵，数量不超过k
    #这里的 states[next]记录的是这块数组上次使用时写入过的精灵编号
    states = [[],[]]
    dp[0][0] = 0
    for i in range(m):
        b = arr[i]
        cur = i%2
        next = 1 - cur
        #只清空下一层上次使用过的位置
        dp[next][0] = float("inf")
        for j in states[next]:
            dp[next][j] = float("inf")
        #states[cur]表示的是当前这一层dp中可能存活在场上的精灵编号
        for j in states[cur]:
            win = j in g[b]
            lose = b in g[j]
            if(not win and lose):
                dp[cur][0] = min(dp[cur][0],dp[cur][j])
            elif(not win and not lose):
                dp[next][0] = min(dp[next][0],dp[cur][j])
        #从空场派出b号精灵，可以与对手同归于尽
        dp[next][0] = min(dp[next][0],dp[cur][0] + 1)
        #击败b后仍然存活的精灵，只可能是克制b的精灵
        for j in g[b]:
            cost = min(dp[cur][j],dp[cur][0] + 1)
            dp[next][j] = min(dp[next][j],cost)
        states[next] = g[b]
    print(min(dp[m%2]))

solution2()
