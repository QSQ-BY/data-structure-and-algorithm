""" 题目描述
给出一个长度不超过 200 的由小写英文字母组成的字母串（该字串以每行 20 个字母的方式输入，且保证每行一定为 20 个）。要求将此字母串分成 k 份，且每份中包含的单词个数加起来总数最大。

每份中包含的单词可以部分重叠。当选用一个单词之后，其第一个字母不能再用。例如字符串 this 中可包含 this 和 is，选用 this 之后就不能包含 th。

单词在给出的一个不超过 6 个单词的字典中。

要求输出最大的个数。

输入格式
每组的第一行有两个正整数 p,k。 p 表示字串的行数，k 表示分为 k 个部分。

接下来的 p 行，每行均有 20 个字符。

再接下来有一个正整数 s，表示字典中单词个数。 接下来的 s 行，每行均有一个单词。

输出格式
1个整数，分别对应每组测试数据的相应结果。

输入输出样例
输入 #1复制

1 3
thisisabookyouareaoh
4
is
a
ok
sab
输出 #1复制

7
说明/提示
【数据范围】

对于 100% 的数据，2≤k≤40，1≤s≤6。

【样例解释】

划分方案为 this / isabookyoua / reaoh

【题目来源】

NOIP 2001 提高组第三题 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

p,k = read()
sentence = ""
for _ in range(p):
    cur_sentence = input().decode().strip()
    sentence += cur_sentence
s = int(input())
words = []
for _ in range(s):
    word = input().decode().strip()
    words.append(word)

words = set(words)
n = len(sentence)

# end[i]：从 i 开始匹配到的最短单词的右端点（不包含）
end = [n + 1] * n
for i in range(n):
    for word in words:
        if sentence.startswith(word, i):
            end[i] = min(end[i], i + len(word))

score = [[0] * (n + 1) for _ in range(n + 1)]
for r in range(1, n + 1):
    for l in range(r - 1, -1, -1):
        score[l][r] = score[l + 1][r] + (end[l] <= r)

dp = [[-1] * (k + 1) for _ in range(n + 1)]
dp[0][0] = 0
for t in range(1, k + 1):
    for i in range(t, n + 1):
        for j in range(t - 1, i):
            if dp[j][t - 1] != -1:
                dp[i][t] = max(dp[i][t], dp[j][t - 1] + score[j][i])

print(dp[n][k])
