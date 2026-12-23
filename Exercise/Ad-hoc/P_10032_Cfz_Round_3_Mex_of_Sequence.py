""" 题目描述
请注意本题特殊的时间限制。

给定一个长度为 n 的序列 a 和一个整数 m。

我们定义一次操作为，同时将序列 a 中的每个元素 a 
i
​
  替换为序列 a 中除 a 
i
​
  以外的所有元素的 mex。

你需要求出进行 m 次操作后的序列 a。

其中，一个序列的 mex 为该序列中未出现过的最小自然数，例如：

mex{1,2,3}=0；
mex{0}=1；
mex{1,0,2,4}=3；
mex{2,1,3,0,2}=4。
特别地，当序列为空时，该序列的 mex 为 0。

输入格式
本题有多组测试数据。

第一行输入一个整数 T，表示测试数据组数。

接下来依次输入每组测试数据。对于每组测试数据：

第一行输入两个整数 n,m。
第二行输入 n 个整数，表示给定的序列 a。
输出格式
对于每组测试数据，输出一行，包含用空格分隔的 n 个整数，表示进行 m 次操作后的序列 a。

输入输出样例
输入 #1复制

3
4 1
1 0 1 2
4 5
9 9 6 1
3 5
1 3 0
输出 #1复制

3 0 3 2
0 0 0 0
1 2 0
说明/提示
「样例解释 #1」
对于第 1 组数据，因为 mex{0,1,2}=3，mex{1,1,2}=0，mex{1,0,2}=3，mex{1,0,1}=2，所以进行 1 次操作后的序列 a 为 {3,0,3,2}。

「数据范围」
设 ∑n 表示单个测试点中 n 的和。

对于所有数据，1≤T≤1000，1≤n≤10 
6
 ，1≤m≤10 
9
 ，0≤a 
i
​
 ≤10 
9
 ，∑n≤10 
6
 。

只有你通过本题的所有测试点，你才能获得本题的分数。 """

import sys
from array import array
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
t = int(input())
#进行一轮的计算，即算出所有数字抛去自己的mex
def calculate(arr:list):
    n = len(arr)
    ans = [0]*n
    cnt = array("q",[0]*(n + 1))
    for number in arr:
        if(number > n):
            continue
        cnt[number] += 1
    mex = 0
    while(cnt[mex] != 0):
        mex += 1
    for i,number in enumerate(arr):
        if(number > n):
            ans[i] = mex
            continue
        if(number <= mex and cnt[number] == 1):
            ans[i] = number
        else:
            ans[i] = mex
    return ans

for _ in range(t):
    n,k = read()
    arr = list(read())
    cnt = 0
    #如果一个序列同时出现了两个以上的0
    #那么在经过一次的变化之后，所有的数字都不可能为0
    #那么之后的所有操作整个arr都会直接进入01的循环
    #如果整个序列连一个0都没有的话，在第一次就会直接变为0并进入循环
    mex = 0
    for number in arr:
        if(number == 0):
            cnt += 1
        if(number == mex + 1):
            mex = number
    if(cnt == 0):
        if(n == 1 or k%2 == 1):
            ans = [0]*(n)
            print(*ans)
        elif(k%2 == 0):
            ans = [1]*n
            print(*ans)
    elif(cnt == 1):
        temp = calculate(arr)       # 第 1 轮
        if(k == 1):
            print(*temp)
        else:
            ans1 = calculate(temp)  # 第 2 轮
            if(k%2 == 0):
                print(*ans1)
            else:
                ans2 = calculate(ans1)  # 第 3 轮
                print(*ans2)
    elif(cnt >= 2):
        if(k == 1):
            ans = calculate(arr)
            print(*ans)
        else:
            if(k%2 == 0):
                ans = [0]*(n)
                print(*ans)
            elif(k%2 == 1):
                ans = [1]*n
                print(*ans)
