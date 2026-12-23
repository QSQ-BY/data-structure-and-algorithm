""" 链接：https://ac.nowcoder.com/acm/contest/144191/B
来源：牛客网

题目描述 
给定一个数字串 
𝑠
s，请在两个相邻数字之间填入一个乘号，将左右两段各读作一个十进制整数。两段都必须非空，允许前导零。
请计算有多少个填入位置能使两个整数的乘积为奇数。
输入描述:
输入一个只包含数字 
0
0 至 
9
9 的字符串 
𝑠
(
2
≤
len
(
𝑠
)
≤
2
×
1
0
5
)
s(2≤len(s)≤2×10 
5
 )。其中 
len
(
𝑠
)
len(s) 表示 
𝑠
s 的长度。
输出描述:
输出一个整数，表示满足条件的位置数。
示例1
输入
复制
10305
输出
复制
2
说明
两种填法为 
1
×
0305
1×0305、
103
×
05
103×05。
示例2
输入
复制
1350
输出
复制
0 """

import sys
input = sys.stdin.buffer.readline

number = input().decode().strip()
tail = int(number[-1])
if(tail % 2 == 0):
    print(0)
    sys.exit()
n = len(number)
ans = 0
for i in range(n-1):
    num = int(number[i])
    if(num%2 == 1):
        ans += 1

print(ans)