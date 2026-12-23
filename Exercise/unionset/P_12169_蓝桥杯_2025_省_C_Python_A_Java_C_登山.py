""" 题目描述
小蓝正在登山，山峰的高度构成 n 行 m 列的正整数矩阵，a 
i,j
​
  表示第 i 行第 j 列格子 (i,j) 上的山峰的高度。小蓝以一种特别的方式进行登山，如果他此刻在第 p 行第 q 列的格子 (p,q) 上，那么下一步可以选择：

走到格子 (i,q)，满足 a 
i,q
​
 <a 
p,q
​
  且 i>p；
走到格子 (i,q)，满足 a 
i,q
​
 >a 
p,q
​
  且 i<p；
走到格子 (p,j)，满足 a 
p,j
​
 <a 
p,q
​
  且 j>q；
走到格子 (p,j)，满足 a 
p,j
​
 >a 
p,q
​
  且 j<q。
小蓝想知道，如果他依次从每一个格子开始出发，按照最优策略，他最高能到达的山峰的高度的平均值是多少？

输入格式
输入的第一行包含两个正整数 n,m，用一个空格分隔。

接下来 n 行，每行包含 m 个正整数。其中第 i 行包含 a 
i,1
​
 ,a 
i,2
​
 ,⋯,a 
i,m
​
 ，相邻整数之间使用一个空格分隔。

输出格式
输出一行包含一个实数表示答案，四舍五入保留正好 6 位小数。

输入输出样例
输入 #1复制

2 2
1 3
3 2
输出 #1复制

2.500000
输入 #2复制

2 3
2 4 1
4 2 5
输出 #2复制

4.166667
说明/提示
样例说明 1
除了从格子 (1,1) 出发以外，其他格子都能到达高度为 3 的山峰，(1+3+3+3)/4=2.5。

样例说明 2
每个格子能到达的高度：

4
4
​
  
4
4
​
  
4
5
​
 
其中 (1,1) 可以先到达格子 (1,3) 再到达格子 (1,2)。

评测用例规模与约定
对于 40% 的评测用例，1≤n,m≤10 
2
 ；
对于所有评测用例，1≤n,m≤10 
4
 ，1≤n×m≤10 
6
 ，1≤a 
ij
​
 ≤10 
9
 。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

class UnionSet:
    def __init__(self,n:int):
        self.parent = list(range(n))
        self.size = [1]*n
        self.component_count = n
    def find(self,x:int):
        root = x
        while(self.parent[root] != root):
            root = self.parent[root]
        while(self.parent[x] != root):
            next_x = self.parent[x]
            self.parent[x] = root
            x = next_x
        return root
    def merge(self,a:int,b:int):
        root_a = self.find(a)
        root_b = self.find(b)
        if(root_a == root_b):
            return 0
        if(self.size[root_a] > self.size[root_b]):
            root_a,root_b = root_b,root_a
        self.parent[root_a] = root_b
        self.size[root_b] += self.size[root_a]
        self.component_count -= 1
        return 1
n,m = read()
g = [[]for _ in range(n)]
for i in range(n):
    g[i] = list(read())
def index(i,j):
    return i*(m) + j

def solution1():
    u = UnionSet(n*m)
    for i in range(n):
        for j in range(m):
            for k in range(i+1,n):
                if(g[i][j] > g[k][j]):
                    u.merge(index(i,j),index(k,j))
            for v in range(j+1,m):
                if(g[i][j] > g[i][v]):
                    u.merge(index(i,j),index(i,v))
    h = {}
    for i in range(n):
        for j in range(m):
            root = u.find(index(i,j))
            if(root in h):
                h[root] = max(h[root],g[i][j])
            else:
                h[root] = g[i][j]
    ans = sum(height*u.size[root] for root,height in h.items())/(n*m)
    print(f"{ans:.6f}")

def solution2():
    u = UnionSet(n*m)

    # 处理每一行：前缀最大值大于后缀最小值，则分界线两侧连通
    for i in range(n):
        suf = [0]*m
        suf[-1] = g[i][-1]
        for j in range(m-2,-1,-1):
            suf[j] = min(g[i][j],suf[j+1])
        mx = g[i][0]
        for j in range(m-1):
            mx = max(mx,g[i][j])
            if(mx > suf[j+1]):
                u.merge(index(i,j),index(i,j+1))

    # 处理每一列
    for j in range(m):
        suf = [0]*n
        suf[-1] = g[-1][j]
        for i in range(n-2,-1,-1):
            suf[i] = min(g[i][j],suf[i+1])
        mx = g[0][j]
        for i in range(n-1):
            mx = max(mx,g[i][j])
            if(mx > suf[i+1]):
                u.merge(index(i,j),index(i+1,j))

    h = {}
    for i in range(n):
        for j in range(m):
            root = u.find(index(i,j))
            if(root in h):
                h[root] = max(h[root],g[i][j])
            else:
                h[root] = g[i][j]
    ans = sum(height*u.size[root] for root,height in h.items())/(n*m)
    print(f"{ans:.6f}")

solution2()
