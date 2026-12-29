""" 题目描述
机器人收到 N 条指令，但它不想走到障碍物上或走出边界，所以决定拒绝一些指令。求最少拒绝多少条指令？

FORWARD 前进 1

BACK 后退 1

LEFT 左转 90 度

RIGHT 右转 90 度

初始时，机器人是面对着上方的。

输入格式
第一行 M,N,X 
0
​
 ,Y 
0
​
  (M≤100,N≤1000)，表示场地大小为 M×M，共有 N 条指令，起点 (X 
0
​
 ,Y 
0
​
 )。

接下来一个 M×M 矩阵，表示场地。其中 . 为场地，*为障碍物。

接下来 N 行，表示 N 条命令。

输出格式
一个数，表示最少拒绝多少条命令。

输入输出样例
输入 #1复制

4 7 3 3
.***
..**
*..*
****
LEFT
FORWARD
LEFT
BACK
FORWARD
RIGHT
FORWARD
输出 #1复制

1 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
m,n,x,y = read()
g = [[]for _ in range(m)]
for i in range(m):
    g[i] = input().decode().strip()
operations = []
for _ in range(n):
    op = input().decode().strip()
    operations.append(op)
#dp[i][x][y][d]表示机器人在处理完前i条指令
#位于(x,y)点且朝向为d的时候最少拒绝的步数

# 下标从0开始
x -= 1
y -= 1

# 上、右、下、左
dx = [-1, 0, 1, 0]
dy = [0, 1, 0, -1]
INF = float('inf')
# dp[指令数][行][列][方向]
dp = [[[[INF] * 4 for _ in range(m)]
    for _ in range(m)] for _ in range(2)]

# 初始状态，面朝上方
dp[0][x][y][0] = 0

for i in range(n):
    op = operations[i]
    cur = i%2
    nxt = 1 - cur
    dp[nxt] = [[[INF] * 4 for _ in range(m)]for _ in range(m)]
    for x in range(m):
        for y in range(m):
            for d in range(4):
                # 跳过不可达状态
                if dp[cur][x][y][d] == INF:
                    continue
                cost = dp[cur][x][y][d]
                # 1. 拒绝当前指令
                dp[nxt][x][y][d] = min(
                    dp[nxt][x][y][d], cost + 1
                )

                # 2. 执行当前指令
                nx, ny, nd = x, y, d

                if op == 'LEFT':
                    nd = (d - 1) % 4
                elif op == 'RIGHT':
                    nd = (d + 1) % 4
                elif op == 'FORWARD':
                    nx += dx[d]
                    ny += dy[d]
                elif op == 'BACK':
                    nx -= dx[d]
                    ny -= dy[d]
                # 判断是否越界或遇到障碍物
                if not (0 <= nx < m and 0 <= ny < m):
                    continue
                if g[nx][ny] == '*':
                    continue
                dp[nxt][nx][ny][nd] = min(
                    dp[nxt][nx][ny][nd], cost
                )

# 枚举所有可能的终点和朝向
ans = INF
for x in range(m):
    for y in range(m):
        for d in range(4):
            ans = min(ans, dp[n%2][x][y][d])

print(ans)