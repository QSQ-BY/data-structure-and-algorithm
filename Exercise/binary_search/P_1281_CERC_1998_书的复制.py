""" 题目背景
大多数人的错误原因：尽可能让前面的人少抄写，如果前几个人可以不写则不写，对应的人输出 0 0 。

不过，已经修改数据，保证每个人都有活可干。

题目描述
现在要把 m 本有顺序的书分给 k 个人复制（抄写），每一个人的抄写速度都一样，一本书不允许给两个（或以上）的人抄写，分给每一个人的书，必须是连续的，比如不能把第一、第三、第四本书给同一个人抄写。

现在请你设计一种方案，使得复制时间最短。复制时间为抄写页数最多的人用去的时间。

输入格式
第一行两个整数 m,k。

第二行 m 个整数，第 i 个整数表示第 i 本书的页数。

输出格式
共 k 行，每行两个整数，第 i 行表示第 i 个人抄写的书的起始编号和终止编号。 k 行的起始编号应该从小到大排列，如果有多解，则尽可能让前面的人少抄写。

输入输出样例
输入 #1复制

9 3
1 2 3 4 5 6 7 8 9
输出 #1复制

1 5
6 7
8 9
说明/提示
1≤k≤m≤500，所有书的页数都是正整数且不超过 10 
4
 。 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
n,m = read()
cost = list(read())
left = max(cost)
right = sum(cost)
#检查能付保证每一个人的工作量都小于等于mid
#01二分模型
def check(limit:int):
    remain = m-1
    cur_sum = 0
    for number in cost:
        if(number > limit):
            return 0
        if(remain < 0):
            return 0
        if(cur_sum + number > limit):
            cur_sum = number
            remain -= 1
        else:
            cur_sum += number
        if(remain < 0):
            return 0
    return True
while(left < right):
    mid = (left + right)//2
    if(check(mid) == 0):
        left = mid+1
    else:
        right = mid

cur_sum = 0
ans = []
end = n
for i in range(m, 0, -1):
    r = end
    cur_sum = 0
    while end >= i and cur_sum + cost[end-1] <= left:
        cur_sum += cost[end-1]
        end -= 1
    ans.append((end+1, r))

for l, r in reversed(ans):
    print(l, r)