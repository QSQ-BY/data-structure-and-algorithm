""" 链接：https://ac.nowcoder.com/acm/contest/144191/C
来源：牛客网

题目描述 
给定一个 
𝑛
n 行 
𝑚
m 列的矩阵，每个格子中是 
0
0 或 
1
1。你需要选择两个不同的格子，将其中的 
0
0 变成 
1
1、
1
1 变成 
0
0。
请计算有多少种选法，能使每一行、每一列中 
1
1 的个数都变成偶数。
输入描述:
第一行输入两个整数 
𝑛
,
𝑚
(
1
≤
𝑛
,
𝑚
≤
1000
;
2
≤
𝑛
×
𝑚
)
n,m(1≤n,m≤1000;2≤n×m)，表示矩阵的行数、列数。
此后 
𝑛
n 行，第 
𝑖
i 行输入一个长度为 
𝑚
m 的仅包含 
0
,
1
0,1 的字符串 
𝑠
𝑖
s 
i
​
 ，表示矩阵的第 
𝑖
i 行。
输出描述:
输出一个整数，表示选法数量。
示例1
输入
复制
2 2
10
01
输出
复制
2
说明
选择两个 
1
1，或选择两个 
0
0，均能使所有行、列中 
1
1 的个数变成偶数。
示例2
输入
复制
2 1
0
0
输出
复制
0 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n,m = read()
g = [[]for _ in range(n)]
for i in range(n):
    g[i] = input().decode().strip()
row = [0]*n
column = [0]*(m)
for i in range(n):
    for j in range(m):
        number = int(g[i][j])
        row[i] += number
        column[j] += number
row_bad = 0
column_bad = 0
for x in row:
    row_bad += x%2
for x in column:
    column_bad += x%2

# 两个格子在同一列，改变两行的奇偶性。
if(row_bad == 2 and column_bad == 0):
    print(m)
# 两个格子在同一行，改变两列的奇偶性。
elif(row_bad == 0 and column_bad == 2):
    print(n)
# 两行、两列均为奇数，两种对角线配对都可行。
elif(row_bad == 2 and column_bad == 2):
    print(2)
else:
    print(0)

