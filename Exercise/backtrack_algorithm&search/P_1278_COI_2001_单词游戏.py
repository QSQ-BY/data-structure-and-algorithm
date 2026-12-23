""" 题目描述
Io 和 Ao 在玩一个单词游戏。

他们轮流说出一个仅包含元音字母的单词，并且后一个单词的第一个字母必须与前一个单词的最后一个字母一致。

游戏可以从任何一个单词开始。

任何单词禁止说两遍，游戏中只能使用给定词典中含有的单词。

游戏的复杂度定义为游戏中所使用的单词长度总和。

编写程序，求出使用一本给定的词典来玩这个游戏所能达到的游戏最大可能复杂度。

输入格式
输入文件的第一行，包含一个自然数 N(1≤N≤16)，N 表示一本字典中包含的单词数量。以下的每一行包含字典中的一个单词，每一个单词是由字母 A、E、I、O 和 U 组成的一个字符串，每个单词的长度将小于等于 100，所有的单词是不一样的。

输出格式
输出文件仅有一行，表示该游戏的最大可能复杂度。

输入输出样例
输入 #1复制

5
IOO
IUUO
AI
OIOOI
AOOI
输出 #1复制

16 """

import sys
from functools import cache
input = sys.stdin.buffer.readline
n = int(input())

h = {}
c = ["A","E","I","O","U"]
for i,ch in enumerate(c):
    h[ch] = i

g = [[]for _ in range(n)]
edges = []
for i in range(n):
    new = input().decode().strip()
    length = len(new)
    head = new[0]
    tail = new[-1]
    g[h[head]].append((h[tail],length,i))

@cache
def dfs(cur,mask):
    best = 0
    for next,length,i in g[cur]:
        if(mask&(1<<i)):
            continue
        best = max(best,length + dfs(next,mask|(1<<i)))
    return best

ans = 0
for start in range(n):
    ans = max(ans,dfs(start,0))
print(ans)