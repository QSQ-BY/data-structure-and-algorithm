""" 题目背景
本题测试数据可能较水，仅供参考。

题目描述
小蓝在玩一款种地游戏。现在他被分配给了两块大小均为 N×N 的正方形区域。这两块区域都按照 N×N 的规格进行了均等划分，划分成了若干块面积相同的小区域，其中每块小区域要么是岩石，要么就是土壤，在垂直或者水平方向上相邻的土壤可以组成一块土地。现在小蓝想要对这两块区域沿着边缘进行合并，他想知道合并以后可以得到的最大的一块土地的面积是多少（土地的面积就是土地中土壤小区域的块数）？

在进行合并时，小区域之间必须对齐。可以在两块方形区域的任何一条边上进行合并，可以对两块方形区域进行 90 度、180 度、270 度、360 度的旋转，但不可以进行上下或左右翻转，并且两块方形区域不可以发生重叠。

输入格式
第一行一个整数 N 表示区域大小。

接下来 N 行表示第一块区域，每行 N 个值为 0 或 1 的整数，相邻的整数之间用空格进行分隔。值为 0 表示这块小区域是岩石，值为 1 表示这块小区域是土壤。

再接下来 N 行表示第二块区域，每行 N 个值为 0 或 1 的整数，相邻的整数之间用空格进行分隔。值为 0 表示这块小区域是岩石，值为 1 表示这块小区域是土壤。

输出格式
一个整数表示将两块区域合并之后可以产生的最大的土地面积。

输入输出样例
输入 #1复制

4
0 1 1 0
1 0 1 1
1 0 1 0
1 1 1 0
0 0 1 0
0 1 1 0
1 0 0 0
1 1 1 1
输出 #1复制

15
说明/提示
样例说明
第一张图展示了样例中的两块区域的布局。第二张图展示了其中一种最佳的合并方式，此时最大的土地面积为 15。



评测用例规模与约定
对于 30% 的数据，1≤N≤5。
对于 60% 的数据，1≤N≤15。
对于 100% 的数据，1≤N≤50。 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

def rotate(g:list[list])->list[list]:
    n = len(g)
    ret = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            ret[j][n-1-i] = g[i][j]
    return ret

class UnionSet:
    def __init__(self,n):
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
    def merge(self,a:int,b:int)->int:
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
def calculate(g:list[list],n)->int:
    directions = [(1,0),(0,1)]
    u = UnionSet(2*n*n)
    flag = False
    for i in range(2*n):
        for j in range(n):
            if(g[i][j] == 0):
                continue
            flag = True
            index1 = i*n + j
            for dx,dy in directions:
                # 先只合并两块区域各自内部的土壤
                if(i == n-1 and dx == 1):
                    continue
                nx = i + dx
                ny = j + dy
                if(nx<0 or nx>=2*n or ny<0 or ny >= n or g[nx][ny] == 0):
                    continue
                index2 = nx*n + ny
                u.merge(index1,index2)
    if(flag == False):
        return 0
    ans = max(u.size)
    # offset > 0 表示下方区域向右移动，offset < 0 表示向左移动
    for offset in range(-(n-1),n):
        shifted = UnionSet(0)
        shifted.parent = u.parent[:]
        shifted.size = u.size[:]
        shifted.component_count = u.component_count
        # 上方第 j 列，对应下方第 j-offset 列
        for j in range(max(0,offset),min(n,n+offset)):
            if(g[n-1][j] == 0 or g[n][j-offset] == 0):
                continue
            index1 = (n-1)*n + j
            index2 = n*n + j-offset
            shifted.merge(index1,index2)
            ans = max(ans,shifted.size[shifted.find(index1)])
    return ans
n = int(input())
g1 = [[]for _ in range(n)]
g2 = [[]for _ in range(n)]
for i in range(n):
    g1[i] = list(read())
for i in range(n):
    g2[i] = list(read())
ans = 0
for i in range(4):
    g1 = rotate(g1)
    for j in range(4):
        g2 = rotate(g2)
        g = g1+g2
        ans = max(ans,calculate(g,n))
print(ans)
