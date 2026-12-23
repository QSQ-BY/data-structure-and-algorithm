""" 题目描述
构造一个 n 行 n 列的矩阵，满足以下所有条件：

矩阵的元素是从 1 到 2n 的整数（含两端）。
每个从 1 到 2n 的整数（含两端）在矩阵里至少出现一次。
令 a 
i,j
​
  表示第 i 行第 j 列的元素，恰有一个整数四元组 (x,y,z,w) 满足：
1≤x<z≤n。
1≤y<w≤n。
a 
x,y
​
 ，a 
x,w
​
 ，a 
z,y
​
 ，a 
z,w
​
  互不相同。
输入格式
每个测试文件仅有一组测试数据。

第一行输入一个整数 n（2≤n≤50）表示矩阵的大小。

输出格式
如果可以构造出这样的矩阵，首先输出一行 Yes。接下来输出 n 行，其中第 i 行输出 n 个由单个空格分隔的整数 a 
i,1
​
 ,a 
i,2
​
 ,⋯,a 
i,n
​
 （1≤a 
i,j
​
 ≤2n），其中 a 
i,j
​
  表示矩阵第 i 行第 j 列的元素。如果有多种合法答案，您可以输出任意一种。

如果无法构造出这样的矩阵，只需要输出一行 No。

输入输出样例
输入 #1复制

2
输出 #1复制

Yes
1 2
3 4
输入 #2复制

3
输出 #2复制

Yes
3 2 6
4 3 3
3 1 5 """
import sys

input = sys.stdin.buffer.readline
n = int(input())

ans = [[0] * n for _ in range(n)]

# 先构造唯一一个四角互不相同的矩形
ans[0][0], ans[0][1] = 1, 2
ans[1][0], ans[1][1] = 3, 4

# 每次新增一行、一列
for k in range(2, n):
    for i in range(k):
        ans[k][i] = ans[i][k] = 2 * k + 1

    ans[k][k] = 2 * k + 2

print("Yes")
for row in ans:
    print(*row)