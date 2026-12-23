""" 题目描述
数学老师给小明出了一道等差数列求和的题目。但是粗心的小明忘记了一部分的数列，只记得其中 N 个整数。

现在给出这 N 个整数，小明想知道包含这 N 个整数的最短的等差数列有几项？

输入格式
输入的第一行包含一个整数 N。

第二行包含 N 个整数 A 
1
​
 ,A 
2
​
 ,⋯,A 
N
​
 （注意 A 
1
​
 ∼A 
N
​
  并不一定是按等差数列中的顺序给出）。

输出格式
输出一个整数表示答案。

输入输出样例
输入 #1复制

5
2 6 4 10 20
输出 #1复制

10
说明/提示
包含 2,6,4,10,20 的最短的等差数列是 2,4,6,8,10,12,14,16,18,20。

对于所有评测用例，2≤N≤10 
5
 ，0≤A 
i
​
 ≤10 
9
 。

蓝桥杯 2019 年省赛 B 组 H 题。 """
import sys
from math import gcd
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
n = int(input())
arr = list(read())
if(n == 1 or n == 2 or n == 0):
    print(n)
    sys.exit()
arr.sort()
diff = arr[1] - arr[0]
for i in range(2,n):
    cur_diff = arr[i] - arr[i-1]
    diff = gcd(diff,cur_diff)
if(diff == 0):
    print(n)
    sys.exit()
ans = (arr[-1] - arr[0])//diff + 1
print(ans)
