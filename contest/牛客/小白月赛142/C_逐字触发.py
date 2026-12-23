""" 链接：https://ac.nowcoder.com/acm/contest/145170/C
来源：牛客网

题目描述 
给定一个长度为 
𝑛
n 的指令串 
𝑠
=
𝑠
1
𝑠
2
…
𝑠
𝑛
s=s 
1
​
 s 
2
​
 …s 
n
​
  和一个正整数 
𝑘
k。结果串 
𝑡
t 仅包含字符 
0
,
1
0,1，初始 
𝑡
=
0
t=0。
第 
𝑖
i 步根据 
𝑠
𝑖
s 
i
​
  在 
𝑡
t 的末尾追加一个字符，规则如下：
∙
 
∙若 
𝑠
𝑖
s 
i
​
  为 
0
0 或 
1
1，则追加 
𝑠
𝑖
s 
i
​
 ；
∙
 
∙若 
𝑠
𝑖
s 
i
​
  为 
C
C，则追加 
𝑡
t 当前的最后一个字符；
∙
 
∙若 
𝑠
𝑖
s 
i
​
  为 
F
F，则追加与 
𝑡
t 当前最后一个字符不同的字符；
∙
 
∙若 
𝑠
𝑖
s 
i
​
  为 
?
?，则任选 
0
0 或 
1
1 追加。

请你判断是否存在一种选法，使得在某一步执行后，
𝑡
t 的末尾有至少 
𝑘
k 个连续的 
1
1。
输入描述:
每个测试文件均包含多组测试数据。第一行输入一个整数 
𝑇
(
1
≤
𝑇
≤
1
0
4
)
T(1≤T≤10 
4
 ) 代表数据组数，每组测试数据描述如下：

第一行输入两个整数 
𝑛
,
𝑘
(
1
≤
𝑘
≤
𝑛
≤
2
×
1
0
5
)
n,k(1≤k≤n≤2×10 
5
 )，表示指令串的长度、所需的连续 
1
1 的最少个数。
第二行输入一个长度为 
𝑛
n 的指令串 
𝑠
s，仅包含字符 
0
,
1
,
C
,
F
,
?
0,1,C,F,?。

除此之外，保证单个测试文件的 
𝑛
n 之和不超过 
2
×
1
0
5
2×10 
5
 。
输出描述:
对于每组测试数据，新起一行。

若存在符合要求的选法，输出 
Yes
Yes，否则输出 
No
No。

您可以以任何大小写形式输出答案。例如，字符串 
yEs
yEs、
yes
yes 和 
Yes
Yes 都将被视为肯定的回答。
示例1
输入
复制
2
5 3
?FCC0
5 3
?F1F1
输出
复制
Yes
No
说明
第一组中，第一步选择追加 
0
0。第 
4
4 步执行后，
𝑡
=
00111
t=00111，末尾已有 
3
3 个连续的 
1
1。即使下一步追加 
0
0，答案仍为 
Yes
Yes。
第二组中，若第一步选择追加 
0
0，最终得到 
001101
001101，最多有 
2
2 个连续的 
1
1。若选择追加 
1
1，最终得到 
010101
010101，最多有 
1
1 个连续的 
1
1。两种选法均不满足要求。 """
import sys
input = sys.stdin.buffer.readline

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    operations = input().decode().strip()
    zero, one = 1, 0
    found = False
    #计算到当前位置为止一共能有多少个连续的1或者连续的0
    for ch in operations:
        if ch == '0':
            zero, one = zero + 1, 0
        elif ch == '1':
            zero, one = 0, one + 1
        elif ch == 'C':
            zero = zero + 1 if zero > 0 else 0
            one = one + 1 if one > 0 else 0
        elif ch == 'F':
            zero, one = (
                1 if one > 0 else 0,
                1 if zero > 0 else 0
            )
        else:  # ?
            zero += 1
            one += 1
        if one >= k:
            found = True
            break
    print("Yes" if found else "No")