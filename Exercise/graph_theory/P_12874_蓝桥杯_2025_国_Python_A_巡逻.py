""" 题目背景
建议 Python 用户选择 PyPy3 提交本题。

题目描述
边境森林中分布着若干重要的哨站，所有哨站之间由隐秘小径相连，形成一张天然的巡逻网络。这张网络的结构恰好是一棵树。为了防止敌人渗透，小蓝每天需要执行固定长度为 k 的巡逻任务。每次巡逻从一个哨站出发，经过不重复地恰好 k 条道路，最终到达另一个哨站。每条道路都有一定的危险值，巡逻路径上危险值的和代表该次巡逻时的风险。两次巡逻路径不相同当且仅当它们的起点不同或终点不同。

现在指挥官希望知道，所有可能的长度为 k 的巡逻路线的风险之和是多少？

输入格式
输入的第一行包含两个正整数 n,k ，用一个空格分隔。

接下来 n−1 行，每行包含三个正整数 u 
i
​
 ,v 
i
​
 ,w 
i
​
  ，相邻整数之间使用一个空格分隔。表示结点 u 
i
​
  和结点 v 
i
​
  之间有一条危险值为 w 
i
​
  边。

输出格式
输出一行包含一个整数表示答案。

输入输出样例
输入 #1复制

7 2
1 2 3
2 4 5
1 3 7
3 5 3
3 6 4
6 7 2
输出 #1复制

104
说明/提示
【样例说明】

所有可能的路径及其风险值如下：

1→2→4:8
2→1→3:10
1→3→5:10
1→3→6:11
5→3→6:7
3→6→7:6
以上路径反过来也是合法的，所以总共有 14 条不同的路径，风险之和为 104。

【评测用例规模与约定】

对于 40% 的评测用例，1≤n≤500；

对于所有评测用例，1≤n≤5000，1≤k≤n，1≤u 
i
​
 ,v 
i
​
 ≤n，1≤w 
i
​
 ≤10 
6
 。 """

import sys
input = sys.stdin.buffer.readline


def read():
    return map(int, input().split())


n, k = read()
graph = [[] for _ in range(n + 1)]

for _ in range(n - 1):
    u, v, w = read()
    graph[u].append((v, w))
    graph[v].append((u, w))

ans = 0

for start in range(1, n + 1):
    # 当前节点、父节点、经过的边数、累计风险
    stack = [(start, 0, 0, 0)]

    while stack:
        u, parent, depth, risk = stack.pop()

        if depth == k:
            ans += risk
            continue

        for v, w in graph[u]:
            if v != parent:
                stack.append((v, u, depth + 1, risk + w))

print(ans)