""" 题目描述
有一辆新能源汽车，这辆车有 n 个电瓶，第 i 个电瓶容量为 a 
i
​
  单位，每消耗 1 单位电力能恰好前进 1 公里。车只能前进，不能反向行驶。你可以选择汽车行驶的每一公里所使用的电力来自哪个电瓶。

汽车在出发前每个电瓶都是充满电的。行驶中途会经过 m 个充电站，第 j 个充电站距离起点 x 
j
​
  公里，并且只能给第 t 
j
​
  个电瓶充电，每个充电站能提供的电力是无限的。

请计算这辆新能源汽车最远可以行驶多少公里。

输入格式
第一行一个整数 T (1≤T≤10 
4
 )，表示测试数据组数。

对于每组数据，第一行两个整数 n,m (1≤n,m≤10 
5
 )，表示汽车电瓶个数和充电站的个数。

第二行 n 个整数 a 
1
​
 ,a 
2
​
 ,…,a 
n
​
  (1≤a 
i
​
 ≤10 
9
 )，分别表示每个电瓶的容量。

接下来 m 行，每行两个整数 x 
j
​
 ,t 
j
​
  (1≤x 
j
​
 ≤10 
9
 , 1≤t 
j
​
 ≤n)，分别表示每个充电站的位置和它能给哪个电瓶充电。

对于每组测试数据，保证 1≤x 
1
​
 <x 
2
​
 <…<x 
m
​
 ≤10 
9
 。所有测试数据的 n 之和与 m 之和均不超过 2⋅10 
5
 。

输出格式
对于每组数据，输出一行一个整数，表示这辆车最远可以行驶多少公里。

输入输出样例
输入 #1复制

2
3 1
3 3 3
8 1
2 2
5 2
1 2
2 1
输出 #1复制

12
9 """

import sys
from heapq import heapify, heappop, heappush, heapreplace

input = sys.stdin.buffer.readline


def farthest(a, charge):
    n, m = len(a), len(charge)
    
    # m 表示后面没有充电站，比所有实际站号都大
    first = [m] * n
    nxt = [m] * m
    for j in range(m - 1, -1, -1):
        b = charge[j][1]
        nxt[j] = first[b]
        first[b] = j

    heap = [(first[b], a[b]) for b in range(n)]
    heapify(heap)

    reach = sum(a)
    cur_pos = 0

    for j, (pos, b) in enumerate(charge):
        if pos > reach:
            break

        need = pos - cur_pos
        while need:
            station, left = heap[0]
            if left <= need:
                need -= left
                heappop(heap)
            else:
                heapreplace(heap, (station, left - need))
                break

        old = 0
        if heap and heap[0][0] == j:
            _, old = heappop(heap)

        heappush(heap, (nxt[j], a[b]))
        reach += a[b] - old
        cur_pos = pos

    return reach


def main():
    T = int(input())
    ans = []
    for _ in range(T):
        n, m = map(int, input().split())
        a = list(map(int, input().split()))
        charge = []
        for _ in range(m):
            pos, target = map(int, input().split())
            charge.append((pos, target - 1))
        ans.append(str(farthest(a, charge)))
    print("\n".join(ans))


if __name__ == "__main__":
    main()

