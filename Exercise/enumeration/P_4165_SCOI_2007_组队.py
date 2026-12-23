""" 题目描述
NBA 每年都有球员选秀环节。通常用速度和身高两项数据来衡量一个篮球运动员的基本素质。假如一支球队里速度最慢的球员速度为 minV，身高最矮的球员高度为 minH，那么这支球队的所有队员都应该满足: A×(height−minH)+B×(speed−minV)≤C 其中 A,B,C 为给定的经验值。这个式子很容易理解，如果一个球队的球员速度和身高差距太大，会造成配合的不协调。

请问作为球队管理层的你，在 N 名选秀球员中，最多能有多少名符合条件的候选球员。

输入格式
第一行四个数 N,A,B,C 下接 N行每行两个数描述一个球员的 height 和 speed。

输出格式
最多候选球员数目。

输入输出样例
输入 #1复制

4 1 2 10
5 1
3 2
2 3
2 1
输出 #1复制

4
说明/提示
数据范围：N≤5000,height,speed≤10000，A,B,C 在长整型以内。 """
import sys
from heapq import heappush,heappop
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
n, a, b, c = read()
players = [tuple(read()) for _ in range(n)]

# 按速度从快到慢排序，提前计算每个人的加权值
by_speed = sorted(
    ((v, h, a * h + b * v) for h, v in players),
    reverse=True
)
ans = 0
# 枚举身高下限
for min_height,v in players:
    heap = []
    base = c + a * min_height

    for min_speed, height, value in by_speed:
        if height < min_height:
            continue

        heappush(heap, -value)
        limit = base + b * min_speed

        # 删除所有加权值超过当前上限的人
        while heap and -heap[0] > limit:
            heappop(heap)
        ans = max(ans,len(heap))

print(ans)
