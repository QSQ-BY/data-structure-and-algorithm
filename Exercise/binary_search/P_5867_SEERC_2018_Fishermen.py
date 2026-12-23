""" 题目描述
大海可以看成平面直角坐标系下的第一象限。海里有 n 条鱼，每个鱼有一个二维坐标。一个点上可能有多条鱼。

海边有 m 个渔夫，每个渔夫有一个 x 坐标，而他们的 y 坐标都是 0。

每个渔夫都有一根长为 l 的钓竿，因此，他能钓到与他距离不超过 l 的鱼。一个 x 坐标为 x 的渔夫和一条坐标为 (a,b) 的鱼之间的距离为 ∣a−x∣+b。

分别计算出对于每个渔夫，他可以钓到多少条鱼。

输入格式
第一行包含三个整数 n,m 和 l (1≤n,m≤2⋅10 
5
 ,1≤l≤10 
9
 )，代表鱼的数量、渔夫的数量和钓鱼竿的长度。

接下来 n 行每行包含两个整数 x 
i
​
  和 y 
i
​
  (1≤x 
i
​
 ,y 
i
​
 ≤10 
9
 )，代表每条鱼的坐标。

接下来一行包含 m 个整数 a 
i
​
  (1≤a 
i
​
 ≤10 
9
 )，代表每个渔夫的 x 坐标。

输出格式
对于每个渔夫，输出一行答案。

输入输出样例
输入 #1复制

8 4 4
7 2
3 3
4 5
5 1
2 2
1 4
8 4
9 4
6 1 4 9
输出 #1复制

2
2
3
2
说明/提示
图片展示了上面的样例中第三个渔夫可以钓到鱼的区域。

 """

import sys
from itertools import accumulate
from bisect import bisect_left,bisect_right
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

#使用区间转换和差分数组的思路，最后会因为坐标x太大而MLE
def solution1():
    n,m,l = read()#鱼的数量，渔夫的数量，钓竿的长度
    fish = []
    limit = 1
    for _ in range(n):
        x,y = read()
        if(y>l):
            continue
        left = max(1,x - l+y)
        right = x + l-y
        limit = max(limit,right)
        fish.append((left,right))
    pos = list(read())
    limit = max(limit,max(pos))
    #每一条鱼都可以转化为一个区间，表示这条鱼可以被区间为[l,r]的迂腐给钓到
    #然后对每个区间进行差分然后求前缀和就是每个渔夫所能钓到的鱼的数量
    cnt = [0]*(limit + 2)
    for left,right in fish:
        cnt[right+1] -= 1
        cnt[left] += 1
    cnt = [*accumulate(cnt)]
    for x in pos:
        print(cnt[x])

#使用二分的做法
def solution2():
    n,m,l = read()#鱼的数量，渔夫的数量，钓竿的长度
    fish = []
    for _ in range(n):
        x,y = read()
        if(y>l):
            continue
        left = max(1,x - l+y)
        right = x + l-y
        fish.append((left,right))
    pos = list(read())
    #对于每一个渔夫x
    #答案 = 左端点<=x的区间数量 - 右端点<x的区间数
    lefts = sorted(left for left,right in fish)
    rights = sorted(right for left,right in fish)
    for x in pos:
        start = bisect_right(lefts,x)
        end = bisect_left(rights,x)
        print(start - end)

solution2()
