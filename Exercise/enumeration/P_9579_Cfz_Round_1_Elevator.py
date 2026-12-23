""" 题目背景
电梯是一个可以让人充分思考的空间。

题目描述
给定两个长度为 n 的数组 a,b。我们称序列 p 是满足条件的，设 p 的长度为 m，当且仅当：

p 
1
​
 =1；
对于所有的 1≤i<m，都有 ∣p 
i
​
 −p 
i+1
​
 ∣=1；
对于所有的 1≤k≤n，都存在一个有序数对 (i,j)，满足 1≤i<j≤m 且 p 
i
​
 =a 
k
​
 ，p 
j
​
 =b 
k
​
 。
你需要输出所有满足条件的序列 p 中，p 的长度的最小值。

输入格式
第一行一个整数 n。

接下来 n 行，第 i 行两个整数 a 
i
​
 ,b 
i
​
 。

输出格式
一个整数，表示所有满足条件的序列 p 中，p 的长度的最小值。

输入输出样例
输入 #1复制

2
3 2
2 5
输出 #1复制

7
输入 #2复制

4
4 7
10 8
9 11
4 2
输出 #2复制

18
说明/提示
【样例解释 #1】
序列 p 的长度的最小值为 7，此时的序列 p 为 {1,2,3,2,3,4,5}。

【数据范围】
对于所有数据，1≤n≤5×10 
5
 ，1≤a 
i
​
 ,b 
i
​
 ≤10 
9
 ，保证 a 
i
​
 

=b 
i
​
 。

本题采用捆绑测试。

子任务编号	分值	n≤	特殊性质
1	9	1	无
2	9	5×10 
5
 	保证 a 
i
​
 <b 
i
​
 
3	21	5×10 
5
 	a 
i
​
 ,b 
i
​
  在 [1,10 
9
 ] 内随机生成
4	27	2000	无
5	34	5×10 
5
 	无 """
import sys

input = sys.stdin.buffer.readline
n = int(input())

highest = 1
down_intervals = []

for _ in range(n):
    a, b = map(int, input().split())
    highest = max(highest, a, b)
    if a > b:
        down_intervals.append((b, a))

# 第一趟：排序并合并所有下行区间
down_intervals.sort()
merged = []
for left, right in down_intervals:
    if merged and left <= merged[-1][1]:
        prev_left, prev_right = merged[-1]
        merged[-1] = (prev_left, max(prev_right, right))
    else:
        merged.append((left, right))
down_intervals = merged
del merged

# 第二趟：枚举最终停在哪个区间的左端点
round_trip = 0
best_extra = float("inf")
for left, right in down_intervals:
    # 左边的区间提前折返，当前区间和右边的区间由最终下行覆盖
    best_extra = min(best_extra, round_trip + highest - left)

    # 下一个候选终点在更高处，届时当前区间也需要折返
    round_trip += 2 * (right - left)
# 枚举停在最高层：所有下行区间都折返
best_extra = min(best_extra, round_trip)
print(highest + best_extra)

