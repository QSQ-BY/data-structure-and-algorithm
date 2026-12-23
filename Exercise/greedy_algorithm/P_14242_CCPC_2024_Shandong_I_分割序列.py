""" 题目描述
给定长度为 n 的整数序列 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
 ，请将序列分成 k 段连续且非空的子数组，使得序列中的每个元素恰属于一个子数组。令 s 
i
​
  表示从左到右第 i 个子数组里的元素之和，对于每个 1≤k≤n，求下式的最大值。

i=1
∑
k
​
 i×s 
i
​
 
更正式地，对于每个 1≤k≤n，令 r 
0
​
 =0 以及 r 
k
​
 =n，您需要找到 (k−1) 个整数 r 
1
​
 ,r 
2
​
 ,⋯,r 
k−1
​
  满足 r 
0
​
 <r 
1
​
 <r 
2
​
 <⋯<r 
k−1
​
 <r 
k
​
 ，并最大化下式的值。

i=1
∑
k
​
 i×( 
j=r 
i−1
​
 +1
∑
r 
i
​
 
​
 a 
j
​
 )
输入格式
有多组测试数据。第一行输入一个整数 T 表示测试数据组数，对于每组测试数据：

第一行输入一个整数 n（1≤n≤5×10 
5
 ）表示序列的长度。

第二行输入 n 个整数 a 
1
​
 ,a 
2
​
 ,⋯,a 
n
​
 （−10 
6
 ≤a 
i
​
 ≤10 
6
 ）表示序列。

保证所有数据 n 之和不超过 5×10 
5
 。

输出格式
每组数据输出一行 n 个由单个空格分隔的整数 v 
1
​
 ,v 
2
​
 ,⋯,v 
n
​
 ，其中 v 
i
​
  表示 k=i 时的答案。

输入输出样例
输入 #1复制

2
6
1 3 -4 5 -1 -2
1
100
输出 #1复制

2 4 5 3 1 -2
100
说明/提示
对于第一组样例数据，考虑 k=3，可以将序列分割为 {{1},{3,−4},{5,−1,−2}}。答案是 1×1+2×(3−4)+3×(5−1−2)=5。 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
#每一次序列分割相当于给原来的序列增加一段后缀的和，
#所以只需要求解后缀和并排序就可以了
t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(read())
    ans = [sum(arr)]
    suffix = [-1]*(n)
    suffix[-1] = arr[-1]
    for i in range(n-2,-1,-1):
        suffix[i] = suffix[i+1] + arr[i]
    suffix = suffix[1:]
    suffix.sort(reverse = True)
    for i in range(n-1):
        new = ans[-1] + suffix[i]
        ans.append(new)
    print(*ans)
