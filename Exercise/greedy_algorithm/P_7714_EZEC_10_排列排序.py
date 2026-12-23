""" 题目描述
给你一个长度为 n 的排列 p 
1
​
 ,p 
2
​
 ,⋯,p 
n
​
 。你需要把它排序。

每次可以花区间长度，即 r−l+1 的代价，选择排列中的任意一段区间 [l,r]，并将 [l,r] 从小到大排序。

现在你可以让他进行若干次这个操作，直到 p 中元素的值从 1 到 n 按升序排序，即对于 1 到 n 的每一个 i，都有 p 
i
​
 =i。

求问花的代价最少为多少？

输入格式
本题有多组询问，第一行有一个数 T 表示询问组数。

对于每组询问：

第一行给出一个整数 n。

第二行 n 个整数，由空格隔开，代表排列 p 中元素的值。

输出格式
T 行，每行一个整数表示一组询问的答案。

输入输出样例
输入 #1复制

2
3
1 3 2
4
3 2 1 4
输出 #1复制

2
3
说明/提示
【样例 1 说明】

对于第一组数据，可选择区间 [2,3] 进行排序。

对于第二组数据，可选择区间 [1,3] 进行排序。

【数据规模与约定】

对于 20% 的数据，n≤4。

对于另 30% 的数据，∑n≤5000。

对于另 10% 的数据，p 
1
​
 =n。

对于 100% 的数据，1≤T,∑n≤10 
6
 。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(read())
    ans = n
    intervals = []
    for i,number in enumerate(arr):
        left = min(i,number-1)
        right = max(i,number-1)
        if(left != right):
            intervals.append((left,right))
    if(not intervals):
        print(0)
        continue
    intervals.sort()
    left = intervals[0][0]
    right = intervals[0][1]
    ans = 0
    for i in range(1,len(intervals)):
        (l,r) = intervals[i]
        if(l <= right):
            right = max(right,r)
        else:
            ans += right - left + 1
            left,right = l,r
    ans += right - left + 1
    print(ans)



