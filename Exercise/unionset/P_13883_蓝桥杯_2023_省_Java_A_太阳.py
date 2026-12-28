""" 题目描述
这天，小蓝在二维坐标系的点 (X,Y) 上放了一个太阳，看做点光源。

他拿来了 n 条线段，将它们平行于 x 轴放置在了坐标系中，第 i 条线段的左端点在 (x 
i
​
 ,y 
i
​
 )，长度为 l 
i
​
 。线段之间不会有重合或部分重合的情况（但可能出现端点相交）。小蓝想知道有多少条线段能被太阳照亮（一条线段有长度大于 0 的部分被照亮就算）。

输入格式
输入的第一行包含三个正整数 n,X,Y，相邻整数之间使用一个空格分隔。

接下来 n 行，第 i 行包含三个整数 x 
i
​
 ,y 
i
​
 ,l 
i
​
 ，相邻整数之间使用一个空格分隔。

输出格式
输出一行包含一个正整数表示答案。

输入输出样例
输入 #1复制

3 10 2000000
5 3 5
6 2 4
0 1 10
输出 #1复制

2
说明/提示
【样例说明】

第一条线段在最上面被照亮，第二条线段被第一条完全挡住，第三条线段左边的一段能被照亮。

【评测用例规模与约定】

对于 30% 的评测用例，n≤1000；

对于所有评测用例，1≤n≤100000，0≤x 
i
​
 ,X≤10 
7
 ，0<y 
i
​
 ≤10 
5
 ，0<l 
i
​
 ≤100，10 
6
 <Y≤10 
7
 。 """
import sys
from math import gcd
from bisect import bisect_left
input = sys.stdin.buffer.readline

def read():
    return map(int,input().split())

n,sx,sy = read()
l = []
for i in range(n):
    x,y,length = read()
    l.append((x,y,length))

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
            return False
        #if(self.size[root_a] > self.size[root_b]):
        #    root_a,root_b = root_b,root_a
        self.parent[root_a] = root_b
        self.size[root_b] += self.size[root_a]
        self.component_count -= 1
        return True


def wrong_solution():
    l.sort(key = lambda x:x[1], reverse = True)
    #分别记录从太阳出发的最左、最右方向向量（保持 dy = sy - y > 0）
    leftx = float("inf")
    lefty = float("inf")
    rightx = float("-inf")
    righty = float("-inf")
    ans = 0
    for i in range(n):
        (x,y,length) = l[i]
        left = x
        right = x+length
        cur_leftx = left - sx
        cur_lefty = sy - y
        g = gcd(cur_leftx,cur_lefty)
        cur_leftx //= g
        cur_lefty //= g

        cur_rightx = right - sx
        cur_righty = sy - y
        g = gcd(cur_rightx,cur_righty)
        cur_rightx //= g
        cur_righty //= g

        if(leftx == float("inf") or rightx == float("-inf")):
            ans += 1
            leftx = cur_leftx
            lefty = cur_lefty
            rightx = cur_rightx
            righty = cur_righty
            continue
        flag = False
        if(cur_leftx*lefty < leftx*cur_lefty):
            leftx = cur_leftx
            lefty = cur_lefty
            flag = True
        if(cur_rightx*righty > rightx*cur_righty):
            rightx = cur_rightx
            righty = cur_righty
            flag = True
        ans += int(flag)
    print(ans)


def correct_solution():
    # 大整数缩放：|x - sx| <= 1e7 且 sy - y <= 1e7，乘 10^15 后整除可完全保序且无浮点误差
    K = 10**15
    segs = []
    pts = []
    for x, y, length in l:
        dy = sy - y
        L = ((x - sx)*K) // dy
        R = ((x + length - sx)*K) // dy
        segs.append((y, L, R))
        pts.append(L)
        pts.append(R)

    segs.sort(key = lambda s: s[0], reverse = True)
    pts = sorted(set(pts))

    # len(pts) 个端点对应 len(pts) - 1 个元区间，下标 len(pts) - 1 作为哨兵
    dsu = UnionSet(len(pts))
    ans = 0
    for _, L, R in segs:
        id_l = bisect_left(pts, L)
        id_r = bisect_left(pts, R)
        lit = False
        j = dsu.find(id_l)
        while j < id_r:
            lit = True
            dsu.merge(j, j + 1)
            j = dsu.find(j)
        if lit:
            ans += 1
    print(ans)

correct_solution()