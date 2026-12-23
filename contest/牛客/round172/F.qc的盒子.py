""" 链接：https://ac.nowcoder.com/acm/contest/144191/F
来源：牛客网

题目描述 
qc 有 
𝑛
n 个盒子和 
𝑛
n 个球，编号均为 
1
1 至 
𝑛
n。最初球 
𝑖
i 在盒子 
𝑖
i 中。
给定 
𝑚
m 次操作，第 
𝑗
j 次操作交换盒子 
𝑢
𝑗
,
𝑣
𝑗
u 
j
​
 ,v 
j
​
  中的球。你可以选择一个起始操作 
𝑘
(
1
≤
𝑘
≤
𝑚
)
k(1≤k≤m)，按以下顺序执行全部操作：

𝑘
,
𝑘
+
1
,
…
,
𝑚
,
1
,
2
,
…
,
𝑘
−
1
k,k+1,…,m,1,2,…,k−1。

执行全部操作后，各球的分值用数组 
𝑤
1
,
𝑤
2
,
…
,
𝑤
𝑛
w 
1
​
 ,w 
2
​
 ,…,w 
n
​
  表示，球 
𝑖
i 若在盒子 
𝑖
i 中，就获得 
𝑤
𝑖
w 
i
​
  分；否则获得 
0
0 分。
请你计算你能够获得的最大总分。
输入描述:
第一行输入两个整数 
𝑛
,
𝑚
(
2
≤
𝑛
≤
2
×
1
0
5
;
 
1
≤
𝑚
≤
2
×
1
0
5
)
n,m(2≤n≤2×10 
5
 ;1≤m≤2×10 
5
 )，表示盒子数、操作数。
第二行输入 
𝑛
n 个整数 
𝑤
1
,
𝑤
2
,
…
,
𝑤
𝑛
(
0
≤
𝑤
𝑖
≤
1
0
9
)
w 
1
​
 ,w 
2
​
 ,…,w 
n
​
 (0≤w 
i
​
 ≤10 
9
 )，表示各球归位时的分值。
此后 
𝑚
m 行，第 
𝑗
j 行输入两个整数 
𝑢
𝑗
,
𝑣
𝑗
(
1
≤
𝑢
𝑗
,
𝑣
𝑗
≤
𝑛
;
 
𝑢
𝑗
≠
𝑣
𝑗
)
u 
j
​
 ,v 
j
​
 (1≤u 
j
​
 ,v 
j
​
 ≤n;u 
j
​
  

​
 =v 
j
​
 )，表示第 
𝑗
j 次操作交换的两个盒子。
输出描述:
输出一个整数，表示最大总分。
示例1
输入
复制
3 3
100 10 1
1 2
2 3
1 2
输出
复制
100
说明
从第 
2
2 次操作开始，执行顺序为第 
2
,
3
,
1
2,3,1 次。后两次都交换盒子 
1
,
2
1,2 中的球，效果抵消，最终只有球 
1
1 归位，获得 
100
100 分。 """
import sys
input = sys.stdin.buffer.readline

def read():
    return map(int, input().split())

n, m = read()
w = [0] + list(read())
operations = []

# box[i] 表示盒子 i 中的球的编号
box = list(range(n + 1))

for _ in range(m):
    u, v = read()
    operations.append((u, v))
    box[u], box[v] = box[v], box[u]

# 从第一个操作开始时，各球是否归位
good = [False] * (n + 1)
score = 0
for i in range(1, n + 1):
    if box[i] == i:
        good[i] = True
        score += w[i]
ans = score
# 从起点 k 转移到起点 k+1
for j in range(m - 1):
    u, v = operations[j]

    score -= w[u] * good[u] + w[v] * good[v]
    good[u], good[v] = good[v], good[u]
    score += w[u] * good[u] + w[v] * good[v]

    ans = max(ans, score)

print(ans)