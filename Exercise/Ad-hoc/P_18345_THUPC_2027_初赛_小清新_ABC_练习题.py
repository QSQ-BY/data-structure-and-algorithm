""" 题目背景
由于这只是一道 ABC 练习题，White 贴心地帮你把无关的内容删掉了。

题目描述
给定两个由小写字母构成的字符串 A,B，你可以对 A 进行以下两种操作：

选取 A 中一个长度为 3 的连续子串 a 
k−1
​
 a 
k
​
 a 
k+1
​
  满足 a 
k−1
​
 =a 
k+1
​
 ，删去字符 a 
k−1
​
  与 a 
k+1
​
 （剩余部分按原顺序拼接）。
选取 A 中一个字符 a 
k
​
  并选择一个小写字母 γ，在 a 
k
​
  两侧分别插入一个字符 γ。
判断能否经过有限次操作将 A 变换为 B。

输入格式
输入的第一行包含一个整数 T (1≤T≤10 
5
 )，表示测试数据组数。

对于每组测试数据：

第一行包含一个由小写字母构成的字符串 A (1≤∣A∣≤10 
6
 )，代表初始字符串。
第二行包含一个由小写字母构成的字符串 B (1≤∣B∣≤10 
6
 )，代表目标字符串。
保证单个测试点中所有测试数据 ∣A∣+∣B∣ 的和不超过 2×10 
6
 。

输出格式
输出一行长度为 T 的字符串。若第 i 组测试数据可以通过操作将 A 变换为 B，则第 i 个字符为 1，否则第 i 个字符为 0。

输入输出样例
输入 #1复制

10
a
aaa
ab
ba
abc
ac
aa
bb
a
b
abc
bca
abac
cbbb
aabb
ccdd
ac
df
aaaa
a
输出 #1复制

1101011100
说明/提示
样例 1 解释
第 1 组数据中，可以进行操作 2，选择 A 中的唯一一个字符 a 
1
​
 ，然后选择小写字母 γ= a，将 A 修改为 aaa 后即满足 A=B。

第 4 组数据中，可以先进行操作 2，选择 A 的一个字符 a 
2
​
  并选择小写字母 γ= b，将 A 修改为 abab，然后进行操作 1 选择 A 的子串 a 
1
​
 a 
2
​
 a 
3
​
 = aba，其满足 a 
1
​
 =a 
3
​
 = a，删去 a 
1
​
  与 a 
3
​
  后 A 变为 bb，满足 A=B。

第 10 组数据中，由于每次操作不改变 A 长度的奇偶性，而 A,B 长度的奇偶性不同，因此无法将 A 变换为 B。 """

import sys
input = sys.stdin.buffer.readline

t = int(input())
ans = []
for _ in range(t):
    s1 = input().decode().strip()
    s2 = input().decode().strip()
    if(len(s1)%2 != len(s2)%2):
        ans.append("0")
        continue
    set1 = {}
    set2 = {}
    for ch in s1:
        if(ch in set1):
            set1[ch] += 1
        else:
            set1[ch] = 1
    for ch in s2:
        if(ch in set2):
            set2[ch] += 1
        else:
            set2[ch] = 1
    if(set2 == set1):
        ans.append("1")
        continue

    flag = 0
    for ch in set2:
        if(ch in set1):
            diff = set2[ch] - set1[ch]
        else:
            diff = set2[ch]
        if(diff % 2 == 1):
            ans.append("0")
            flag = 1
            break
    if(flag == 1):
        continue
    ans.append("1")

print("".join(ans))