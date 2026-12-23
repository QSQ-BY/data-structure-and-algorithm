""" 题目描述
这天，小明在组装齿轮。

他一共有 n 个齿轮，第 i 个齿轮的半径为 r 
i
​
 , 他需要把这 n 个齿轮按一定顺序从左到右组装起来，这样最左边的齿轮转起来之后，可以传递到最右边的齿轮，并且这些齿轮能够起到提升或者降低转速（角速度）的作用。



小明看着这些齿轮，突然有 Q 个疑问: 能否按一定顺序组装这些齿轮使得最右边的齿轮的转速是最左边的齿轮的 q 
i
​
  倍?

输入格式
输入共 Q+2 行，第一行为两个正整数 n,Q, 表示齿轮数量和询问数量。

第二行为 n 个正整数 r 
1
​
 ,r 
2
​
 ,…,r 
n
​
 ，表示每个齿轮的半径。

后面 Q 行，每行一个正整数 q 
i
​
  表示询问。

输出格式
Q 行，对于每个询问，如果存在至少一种组装方案满足条件，输出 YES, 否则输出 NO。

输入输出样例
输入 #1复制

5 3
4 2 3 3 1
2
4
6
输出 #1复制

YES
YES
NO
说明/提示
【样例说明】

询问 1 方案之一：23341。

询问 2 方案之一：42331。

询问 3 没有方案。

【评测用例规模与约定】

对于 15% 的数据，保证 n,Q≤100;

对于 30% 的数据，保证 n,Q≤2000;

对于 100% 的数据，保证 n≥2,n,Q≤2×10 
5
 ;r 
i
​
 ,q 
i
​
 ≤2×10 
5
 。

蓝桥杯 2022 国赛 B 组 I 题。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n, Q = read()  # 表示齿轮数量和查询数量
r = list(read())  # 齿轮半径列表

# 统计每个半径出现的次数
M = max(r)
cnt = [0] * (M + 1)
for radius in r:
    cnt[radius] += 1

# 收集所有存在的半径
radii = []
for i in range(1, M + 1):
    if cnt[i] > 0:
        radii.append(i)

# 预处理所有可行的转速比q
possible = set()
# q=1：首尾必须是两个半径相同的齿轮
if any(cnt[x] >= 2 for x in radii):
    possible.add(1)
# q>=2：首端半径必须是末端半径的整数倍
#调和级数遍历，最后的时间复杂度只有nlogn的时间复杂度
for r_last in radii:
    for r_first in range(2 * r_last, M + 1, r_last):
        if cnt[r_first]:
            possible.add(r_first // r_last)

# 处理Q个查询，O(1)
for _ in range(Q):
    q = int(input())
    print("YES" if q in possible else "NO")
