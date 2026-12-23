""" 链接：https://ac.nowcoder.com/acm/contest/144191/A
来源：牛客网

题目描述 
给定两个正整数 
𝑎
,
𝑏
a,b，在它们中间填入一个正整数 
𝑥
x，得到 
𝑎
,
𝑥
,
𝑏
a,x,b。
要求每对相邻的数中，较大的数都是较小数的两倍。请计算可以填入的不同正整数 
𝑥
x 的个数。
输入描述:
输入两个整数 
𝑎
,
𝑏
(
1
≤
𝑎
,
𝑏
≤
100
)
a,b(1≤a,b≤100)，表示两端的数。
输出描述:
输出一个整数，表示可以填入的不同正整数个数。
示例1
输入
复制
6 6
输出
复制
2
说明
可以填入 
3
3 或 
12
12，得到 
6
,
3
,
6
6,3,6 或 
6
,
12
,
6
6,12,6。
示例2
输入
复制
3 12
输出
复制
1
说明
只有 
𝑥
=
6
x=6 能同时满足两对相邻的数的要求。
示例3
输入
复制
3 5
输出
复制
0 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

a,b = read()
if(a == b and a%2 == 0):
    print(2)
    sys.exit()
if(a == b and a%2 == 1):
    print(1)
    sys.exit()
if(a*4 == b or b*4 == a):
    print(1)
    sys.exit()
print(0)