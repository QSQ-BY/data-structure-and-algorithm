""" 题目描述
题目大意
一共有 T 组数据，每组数据给定一个数 N，请将 N 分解为几个连续正整数的和，如果有多种情况，请输出最小数最大的情况。

输入格式
第一行，一个整数 T，表示数据组数。

第 2 行至第 T+1 行，每行一个整数 N（1≤N≤10 
9
 ），表示要拆分的数字。

输出格式
T 行，每行一个式子，表示拆分结果。

如果无解，请输出 IMPOSSIBLE。

输入输出样例
输入 #1复制

3
8
10
24
输出 #1复制

IMPOSSIBLE
10 = 1 + 2 + 3 + 4
24 = 7 + 8 + 9 """
import sys
from math import isqrt
input = sys.stdin.buffer.readline

t = int(input())
for _ in range(t):
    n = int(input())
    if(n&(n-1) == 0):
        print("IMPOSSIBLE")
        continue
    ans = [f"{n}","="]
#假设首项是a,项数是k,则总和是 (a + a+k-1)*k//2
#(2*a-1+k)*k = 2*n
    #可以直接枚举所有n的因数k
    arr = []
    for k in range(1,isqrt(2*n)+1):
        if(2*n%k != 0):
            continue
        arr.append(k)

    cnt = -1
    for k in arr:
        if(k == 1 or k == n):
            continue
        if(2*n//k - k + 1>0 and (2*n//k - k + 1) %2 == 0):
            a = (2*n//k - k + 1) //2
            cnt = k
            break
    if(cnt == -1):
        print("IMPOSSIBLE")
        continue
    expression = []
    for i in range(cnt):
        expression.append(f"{a}")
        expression.append("+")
        a+=1
    expression.pop()
    ans = ans+expression
    print(*ans)
