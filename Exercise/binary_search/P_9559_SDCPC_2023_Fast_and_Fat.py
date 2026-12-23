""" 题目描述
您正在参加一场团体越野比赛。您的队伍共有 n 名队员，其中第 i 名队员的速度为 v 
i
​
 ，体重为 w 
i
​
 。

比赛允许每名队员独立行动，也允许一名队员背着另一名队员一起行动。当队员 i 背着队员 j 时，如果队员 i 的体重大于等于队员 j，则队员 i 的移动速度不会变化，仍然为 v 
i
​
 ；如果队员 i 的体重小于队员 j，则队员 i 的移动速度会减去两者的体重差值，即变为 v 
i
​
 −(w 
j
​
 −w 
i
​
 )。如果队员 i 的移动速度将变为负数，则队员 i 无法背起队员 j。每名队员最多只能背负另一名队员，被背负的队员无法同时背负其他队员。

所有未被背负的队员中，最慢的队员的速度，即为整个队伍的速度。求整个队伍能达到的最大速度。

输入格式
有多组测试数据。第一行输入一个整数 T 表示测试数据组数，对于每组测试数据：

第一行输入一个整数 n（1≤n≤10 
5
 ）表示队员人数。

对于接下来 n 行，第 i 行输入两个整数 v 
i
​
  和 w 
i
​
 （1≤v 
i
​
 ,w 
i
​
 ≤10 
9
 ）表示第 i 名队员的速度和体重。

保证所有数据中 n 之和不超过 10 
5
 。

输出格式
每组数据输出一个整数，表示整个队伍可以达到的最大速度。

【样例解释】

样例数据的最优策略如下：

队员 1 背起队员 4。因为 w 
1
​
 >w 
4
​
 ，因此队员 1 速度不变，仍然为 10。
队员 3 背起队员 2。因为 w 
3
​
 <w 
2
​
 ，因此队员 3 的速度减少 w 
2
​
 −w 
3
​
 =2，即速度变为 10−2=8。
队员 5 独立行动，速度为 9。
因此答案为 8。

输入输出样例
输入 #1复制

2
5
10 5
1 102
10 100
7 4
9 50
2
1 100
10 1
输出 #1复制

8
1 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

t = int(input())

#检查整个数组能不能经过调整达到速度v
def check(limit, arr):
    slow = []   # 慢人的体重
    caps = []   # 快人的承重上限
    for v, w in arr:
        if v < limit:
            slow.append(w)
        else:
            caps.append(w + v - limit)
    if len(slow) > len(caps):
        return False
    slow.sort(reverse=True)
    caps.sort(reverse=True)
    for t in range(len(slow)):
        if slow[t] > caps[t]:
            return False
    return True


for _ in range(t):
    n = int(input())
    people = []
    left = float("inf")
    right = float("-inf")
    for _ in range(n):
        v,w = read()
        left = min(left,v)
        right = max(right,v)
        people.append((v,w))
    #check表示整个队伍能否达到速度v，10二分模型
    while(left < right):
        mid = (left + right + 1)//2
        if(check(mid,people) == True):
            left = mid
        else:
            right = mid - 1
    print(left)