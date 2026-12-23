""" 题目描述
小苯有一个长度为 n 的排列 a，其中整数 1,2,…,n 各出现一次。数组下标从 1 开始。

每次操作，小苯可以选择两个不同的位置 i,j，交换 a 
i
​
  和 a 
j
​
 ，此次操作的费用为 max(i,j)。

你的任务就是求出将排列变为升序所需的最小总费用。

输入格式
每个测试文件均包含多组测试数据。第一行输入一个整数 T（1≤T≤10 
4
 ），代表数据组数。每组测试数据描述如下：

第一行包含一个整数 n（1≤n≤2×10 
5
 ）。

第二行包含 n 个整数 a 
1
​
 ,a 
2
​
 ,…,a 
n
​
 ，保证它们构成一个长度为 n 的排列，即 1 到 n 的所有正整数都恰好出现了一次。

保证所有测试数据的 n 之和不超过 2×10 
5
 。

输出格式
对于每组测试数据，输出一行一个整数，表示将排列变为升序所需的最小总费用。

输入输出样例
输入 #1复制

3
3
2 3 1
4
1 2 3 4
4
4 3 2 1
输出 #1复制

5
0
7
说明/提示
【样例解释】

第一组测试数据中，先交换位置 3,2，排列变为 [2,1,3]，费用为 3；再交换位置 2,1，排列变为 [1,2,3]，费用为 2。总费用为 5，可以证明这是最小总费用。

第二组测试数据中的排列已经升序，无需操作。

第三组测试数据中，依次交换位置 4,1 和位置 3,2，总费用为 4+3=7，最终排列变为 [1,2,3,4]。

【数据范围】

对于 30% 的测试点，每组测试数据满足 n≤8，且单个输入文件中所有测试数据的 n 之和不超过 100。

对于另外 20% 的测试点，T=1。

对于所有测试点，保证：

1≤T≤10 
4
 ；

1≤n≤2×10 
5
 ，且所有测试数据的 n 之和不超过 2×10 
5
 ；

a 是一个长度为 n 的排列。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(read())
    index = list(range(1,n+1))
    pos = [0]*(n+1)
    for i,number in enumerate(arr):
        pos[number] = i
    ans = 0
    for number in range(n,0,-1):
        position = pos[number]
        #当前数字已经在自己应该在的位置上
        if(position == number - 1):
            continue
        #他应该在的位置上现在放的是什么数字
        cur = arr[number - 1]
        arr[number-1],arr[position] = arr[position],arr[number-1]
        pos[cur] = position
        pos[number] = number - 1
        ans += number
    print(ans)



