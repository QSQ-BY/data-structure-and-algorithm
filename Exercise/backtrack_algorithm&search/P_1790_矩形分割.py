""" 题目描述
有一个长为 a，宽为 b 的矩形（1≤a≤6，2≤b≤6）。可以把这个矩形看作是 a×b 个小方格。

我们现在接到了这样的一个任务：请你计算出，把这个矩形分割成两个部分的方法总数。

你不是可以任意地分割这个大的矩形，必须满足：

分割后，每个部分，至少各自均有一个方格是在大矩形的最外边上（即大矩形最外面一环的方格）。

输入格式
输入文件仅包含两个数字，a 和 b。

输出格式
输出仅有一行一个整数，表示分割的方案总数。

输入输出样例
输入 #1复制

3 2
输出 #1复制

15 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
a,b = read()
visit = [[False]*(b+1) for _ in range(a+1)]
directions = [(0,1),(0,-1),(1,0),(-1,0)]

def dfs(x:int,y:int):
    if(x == 0 or x == a or y == 0 or y == b):
        return 1
    visit[x][y] = True
    cnt = 0
    for dx,dy in directions:
        nx,ny = x + dx,y + dy
        if(not visit[nx][ny]):
            cnt += dfs(nx,ny)
    visit[x][y] = False
    return cnt

def start(sx, sy, nx, ny):
    # 标记边界起点，防止路径返回起点
    visit[sx][sy] = True
    count = dfs(nx, ny)
    visit[sx][sy] = False
    return count

ans = 0

# 从上、下边界出发，第一步向内部走
for y in range(1, b):
    ans += start(0, y, 1, y)
    ans += start(a, y, a - 1, y)

# 从左、右边界出发，第一步向内部走
for x in range(1, a):
    ans += start(x, 0, x, 1)
    ans += start(x, b, x, b - 1)

print(ans // 2)