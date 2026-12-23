""" D - Monsters   D - 怪物 / 
Time Limit: 2 sec / Memory Limit: 1024 MiB
时间限制：2 秒 / 内存限制：1024 MiB

×
Until 2026-11-28(Sat) 21:40, posting problem content, impressions, or solution approaches on social media is prohibited by the rules.
在规则禁止之前，不得在社交媒体上发布问题内容、见解或解决方案。

×
AtCoder Rules against Generative AI - Version 20261014
AtCoder 针对生成式 AI 的规则——20261014 版本

It is prohibited to use generative AI in ongoing AtCoder contests. For details, please see this post.
在正在进行的 AtCoder 比赛中禁止使用生成式人工智能。详情请参阅此帖子。

This rule also applies for Unrated participants.
此规则也适用于未评级参赛者。


Score : 
400 points  得分： 
400 分

Problem Statement  问题陈述
There are 
N monsters. The 
i-th monster has level 
L 
i
​
  and strength 
P 
i
​
 .
共有 
N 只怪物。第 
i 只怪物的等级为 
L 
i
​
  ，力量值为 
P 
i
​
  。

Initially, Takahashi is at level 
1. For 
i=1,2,…,N in this order, he does the following.
最初，高桥处于 
1 等级。按照 
i=1,2,…,N 的顺序，他执行以下操作。

If the level of the 
i-th monster is higher than Takahashi's level, he cannot fight that monster, and nothing happens.
如果第 
i 只怪物的等级高于高桥的等级，他就无法与那只怪物战斗，此时不会发生任何事情。
Otherwise, Takahashi chooses whether to fight that monster or not.
否则，高桥就会选择是否与那头怪物战斗。
If he does not fight, nothing happens.
如果他不战斗，就什么都不会发生。
If he fights, Takahashi consumes 
P 
i
​
  stamina to defeat the monster, and his level increases by 
1.
如果他进行战斗，高桥需要消耗 
P 
i
​
  点体力才能击败怪物，同时他的等级也会提升 
1 级。
Determine whether it is possible to defeat the 
N-th monster, and if it is, find the minimum total stamina consumed to do so.
判断是否有可能击败第 
N 只怪物；如果可以，找出做到这一点的最低总体力消耗。

Constraints  约束条件
1≤N≤6000
1≤L 
i
​
 ≤10 
9
 
1≤P 
i
​
 ≤10 
9
 
All given numbers are integers.
所有给出的数字均为整数。
Input  输入
The input is given from Standard Input in the following format:
输入数据从标准输入以如下格式给出：

N
L 
1
​
  
P 
1
​
 
⋮
L 
N
​
  
P 
N
​
 
Output  输出
If it is impossible to defeat the 
N-th monster, print -1.
如果无法击败第 
N 只怪物，则打印 -1 。
If it is possible to defeat the 
N-th monster, print the minimum total stamina consumed up to that point.
如果能够击败第 
N 只怪物，请输出到此时为止所消耗的最小总体力值。 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n = int(input())
monsters = []
for _ in range(n):
    l,p = read()
    monsters.append((l,p))
#dp[i][j]表示高桥经过前i个怪物且等级为j的时候所消耗的最小体力
#判断能否击败第n只怪物，只需要遍历dp[n-1]中等级>=L_n的所有状态即可
INF = float("inf")
dp = [[INF] * (n + 2) for _ in range(n + 1)]
dp[0][1] = 0
#前n-1只都能自由选择打或不打，第n只需要单独判断
for i in range(n - 1):
    l, p = monsters[i]
    #处理完前i只后最高等级是i+1，打完第i只最高到i+2
    for j in range(1, i + 3):
        #选择不打：等级不变，体力不变
        dp[i + 1][j] = dp[i][j]
        #选择打：等级由j-1升到j，要求打之前等级j-1>=l
        if j - 1 >= l:
            dp[i + 1][j] = min(dp[i + 1][j], dp[i][j - 1] + p)

#想打败第n只怪物，必须等级>=L_n，然后花掉P_n
ans = INF
l_n, p_n = monsters[n - 1]
for j in range(l_n, n + 2):
    if dp[n - 1][j] < INF:
        ans = min(ans, dp[n - 1][j] + p_n)
print(-1 if ans == INF else ans)