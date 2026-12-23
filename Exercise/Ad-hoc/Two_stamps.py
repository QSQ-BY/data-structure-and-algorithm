""" Problem Statement  问题陈述
There is an infinite two-dimensional grid, where each cell is represented by a pair of integers 
(r,c). Specifically, there is exactly one cell 
(0,0), and cell 
(r,c) denotes the cell 
r rows below and 
c columns to the right of cell 
(0,0).
存在一个无限的二维网格，每个单元格由一对整数 
(r,c) 表示。具体而言，恰好有一个单元格为 
(0,0) ；而单元格 
(r,c) 则指的是位于单元格 
(0,0) 下方 
r 行、右侧 
c 列处的单元格。
Here, 
r and 
c may be negative: 
r<0 means that the cell is 
−r rows above cell 
(0,0), and 
c<0 means that it is 
−c columns to the left.
此处， 
r 和 
c 可以为负数： 
r<0 表示该单元格位于单元格 
(0,0) 上方 
−r 行处，而 
c<0 表示它位于左侧 
−c 列处。
Initially, all cells are painted white.
最初，所有单元格都被涂成白色。

You are also given sets 
S={(S 
1
r
​
 ,S 
1
c
​
 ),(S 
2
r
​
 ,S 
2
c
​
 ),…,(S 
N
r
​
 ,S 
N
c
​
 )} and 
T={(T 
1
r
​
 ,T 
1
c
​
 ),(T 
2
r
​
 ,T 
2
c
​
 ),…,(T 
M
r
​
 ,T 
M
c
​
 )}, consisting of 
N and 
M pairs of integers, respectively.
你还会得到集合 
S={(S 
1
r
​
 ,S 
1
c
​
 ),(S 
2
r
​
 ,S 
2
c
​
 ),…,(S 
N
r
​
 ,S 
N
c
​
 )} 和 
T={(T 
1
r
​
 ,T 
1
c
​
 ),(T 
2
r
​
 ,T 
2
c
​
 ),…,(T 
M
r
​
 ,T 
M
c
​
 )} ，它们分别由 
N 对整数和 
M 对整数组成。

Takahashi can perform the following operation at most twice.
高桥最多可以进行两次以下操作。

Choose a pair of integers 
(k 
r
 ,k 
c
 ). For each 
1≤i≤N, paint cell 
(S 
i
r
​
 +k 
r
 ,S 
i
c
​
 +k 
c
 ) black.
选择一对整数 
(k 
r
 ,k 
c
 ) 。对于每一个 
1≤i≤N ，将单元格 
(S 
i
r
​
 +k 
r
 ,S 
i
c
​
 +k 
c
 ) 涂成黑色。

Takahashi's goal is to reach a state after the operations where cell 
(T 
i
r
​
 ,T 
i
c
​
 ) is painted black for every 
1≤i≤M, and all other cells are painted white.
高桥的目标是在操作完成后达到这样一种状态：对于每一个 
1≤i≤M ，单元格 
(T 
i
r
​
 ,T 
i
c
​
 ) 都被涂成黑色，而所有其他单元格则被涂成白色。
Determine whether Takahashi can achieve his goal, and if so, print one way to perform the operations.
判断高桥能否实现他的目标，如果可以，则输出一种执行操作的方法。
It is not necessary to minimize the number of operations.
没有必要尽量减少操作次数。

Information for LLMs: https://atcoder.jp/r/HbNJeKHx1cIv9ZvLTZa2pt9gqP3RufC_vGkic-q33mKN6NTjd5G5dDICMXnZY9LiNAJnNBD9x27cDL77LjCU1UEq4A
Information about translation: https://atcoder.jp/r/HbNJeKHx1cIv9ZvLTZa2pt9gqP3RufC_vGkic-q33mKN6NTjd5G5dDICMXnZY9LiNAJnNBD9x27cDL77LjCU1UEq4A?reason=t
Constraints  约束条件
1≤N≤2×10 
5
 
1≤M≤2×10 
5
 
1≤S 
i
r
​
 ,S 
i
c
​
 ≤10 
6
 
1≤T 
i
r
​
 ,T 
i
c
​
 ≤10 
6
 
The pairs 
(S 
i
r
​
 ,S 
i
c
​
 ) are all distinct.
(S 
i
r
​
 ,S 
i
c
​
 ) 这些对都是互不相同的。
The pairs 
(T 
i
r
​
 ,T 
i
c
​
 ) are all distinct.
(T 
i
r
​
 ,T 
i
c
​
 ) 这些对都是互不相同的。
All input values are integers.
所有输入值均为整数。
Input  输入
The input is given from Standard Input in the following format:
输入数据从标准输入以如下格式给出：

N 
M
S 
1
r
​
  
S 
1
c
​
 
S 
2
r
​
  
S 
2
c
​
 
⋮
S 
N
r
​
  
S 
N
c
​
 
T 
1
r
​
  
T 
1
c
​
 
T 
2
r
​
  
T 
2
c
​
 
⋮
T 
M
r
​
  
T 
M
c
​
 
Output  输出
If it is impossible to achieve the goal, print 
−1.
如果无法实现目标，则打印 
−1 。
If it is possible, print the number of operations 
X (
0≤X≤2) on the first line, followed by 
X lines.
如果可能的话，请在第一行打印操作次数 
X （ 
0≤X≤2 ），随后再打印 
X 行。
The 
(i+1)-th line 
(1≤i≤X) should contain the integers 
k 
r
 ,k 
c
  chosen in the 
i-th operation, separated by a space.
第 
(i+1) 行 
(1≤i≤X) 中应包含在 
i 次操作中选出的整数 
k 
r
 ,k 
c
  ，这些数字之间用空格隔开。

If there are multiple ways to achieve the goal, any of them will be accepted.
如果有多种方法可以实现目标，那么任何一种方法都是可以接受的。

Sample Input 1  示例输入 1 复制
Copy  复制
3 5
2 1
1 2
2 3
1 3
2 2
3 1
2 4
3 3
Sample Output 1  示例输出 1 复制
Copy  复制
2
0 1
1 0
We have 
S={(2,1),(1,2),(2,3)} and 
T={(1,3),(2,2),(3,1),(2,4),(3,3)}.
我们有 
S={(2,1),(1,2),(2,3)} 和 
T={(1,3),(2,2),(3,1),(2,4),(3,3)} 。
The left figure below shows cells 
(2,1),(1,2),(2,3), and the right figure below shows cells 
(1,3),(2,2),(3,1),(2,4),(3,3).
下图左侧显示的是 
(2,1),(1,2),(2,3) 单元格，右侧显示的是 
(1,3),(2,2),(3,1),(2,4),(3,3) 单元格。



First, performing the operation with 
(k 
r
 ,k 
c
 )=(0,1) paints the red cells in the left figure below.
首先，使用 
(k 
r
 ,k 
c
 )=(0,1) 执行操作，会涂色下图左侧的红色细胞。
Next, performing the operation with 
(k 
r
 ,k 
c
 )=(1,0) paints the blue and purple cells in the right figure below. The purple cell is one that was already painted in the 
1-st operation.
接下来，使用 
(k 
r
 ,k 
c
 )=(1,0) 执行操作后，会涂色下图中的蓝色和紫色单元格。其中，紫色单元格是在第 
1 次操作中已经涂过色的。
After the 
2 operations, only cells 
(1,3),(2,2),(3,1),(2,4),(3,3) are painted black, so this is one output that satisfies the conditions.
经过 
2 次操作后，只有 
(1,3),(2,2),(3,1),(2,4),(3,3) 号单元格被涂成黑色，因此这是符合条件的一种输出结果。



Sample Input 2  示例输入 2 复制
Copy  复制
2 3
1 1
1 2
1 1
1 2
2 1
Sample Output 2  示例输出 2 复制
Copy  复制
-1
Sample Input 3  示例输入 3 复制
Copy  复制
5 9
1 1
1 2
1 3
1 4
2 1
1 1
1 2
1 3
1 4
1 5
1 6
2 1
2 2
2 3
Sample Output 3  示例输出 3 复制
Copy  复制
-1
It is impossible to paint the cells to satisfy the conditions with at most 
2 operations, so print 
−1.
无法在最多进行 
2 次操作的情况下绘制出满足条件的单元格，因此请输出 
−1 。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n,m = read()
s = []
t = []
for _ in range(n):
    a,b = read()
    s.append((a,b))
for _ in range(m):
    a,b = read()
    t.append((a,b))

# 每次盖章恰好覆盖 n 个不同的点
if m < n or m > 2 * n:
    print(-1)
    sys.exit()

smin, smax = min(s), max(s)
tmin, tmax = min(t), max(t)

dr1 = tmin[0] - smin[0]
dc1 = tmin[1] - smin[1]
dr2 = tmax[0] - smax[0]
dc2 = tmax[1] - smax[1]

painted = set()

for r, c in s:
    painted.add((r + dr1, c + dc1))
    painted.add((r + dr2, c + dc2))

if painted == set(t):
    print(2)
    print(dr1, dc1)
    print(dr2, dc2)
else:
    print(-1)