""" 题目描述
设有 n 个正整数 a 
1
​
 …a 
n
​
 ，请将它们连接成一排，相邻数字首尾相接，组成一个最大的整数。

输入格式
第一行有一个整数，表示数字个数 n。

第二行有 n 个整数，表示给出的 n 个整数 a 
i
​
 。

输出格式
一个正整数，表示最大的整数。

输入输出样例
输入 #1复制

3
13 312 343
输出 #1复制

34331213
输入 #2复制

4
7 13 4 246
输出 #2复制

7424613
说明/提示
对于全部的测试点，保证 1≤n≤20，1≤a 
i
​
 ≤10 
9
 。

NOIP1998 提高组 第二题 """
import sys
from functools import cmp_to_key
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

def cmp(a:int,b:int):
    if(int(str(a) + str(b)) > int(str(b) + str(a))):
        return -1
    elif(int(str(a) + str(b)) < int(str(b) + str(a))):
        return 1
    else:
        return 0
n = int(input())
arr = list(read())
arr.sort(key = cmp_to_key(cmp))

print(*arr,sep = "")
