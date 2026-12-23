""" 题目描述
给定一个包含 n 个整数 a 
1
​
 ,…,a 
n
​
  的列表。你可以执行以下操作：选择某个 a 
i
​
  并将其乘以任意正整数。

你的任务是计算在进行 k 次操作后列表中可能出现的不同整数的最小数量，要求对所有 0≤k≤n 都进行计算。

输入格式
输入的第一行包含一个整数 n(1≤n≤3×10 
5
 )。输入的第二行包含 n 个整数 a 
i
​
 (1≤a 
i
​
 ≤10 
6
 )。

输出格式
输出一行包含 n+1 个整数。第 i 个整数应为在进行 i−1 次操作后列表中可能的不同整数的最小数量。

输入输出样例
输入 #1复制

6
3 4 1 2 1 2
输出 #1复制

4 4 3 3 2 2 1
说明/提示
时间限制：3 秒，内存限制：512 MB。

题面翻译由 ChatGPT-4o 提供。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())


n = int(input())
arr = list(read())
cnt = {}
for number in arr:
    if(number in cnt):
        cnt[number] += 1
    else:
        cnt[number] = 1

d = len(cnt)
mx = max(cnt)

# 标记哪些数在原数组中出现过
present = bytearray(mx + 1)
for x in cnt:
    present[x] = 1

# 能并入已有倍数的种类，其消除代价
merge_costs = []
for x, count in cnt.items():
    for multiple in range(x * 2, mx + 1, x):
        if present[multiple]:
            merge_costs.append(count)
            break

ans = [d] * (n + 1)

# 第一种：消掉 m 种，不新增种类
cost = 0
for m, count in enumerate(sorted(merge_costs), 1):
    cost += count
    ans[cost] = min(ans[cost], d - m)

# 第二种：合并 m 种，产生一个新种类
cost = 0
for m, count in enumerate(sorted(cnt.values()), 1):
    cost += count
    ans[cost] = min(ans[cost], d - m + 1)

# 多出来的操作可以乘以 1，所以答案不会随着操作次数增加而变差
for k in range(1, n + 1):
    ans[k] = min(ans[k], ans[k - 1])

print(*ans)