""" 题目描述
小苯给定一个长度为 n 的非负整数数组 a。

每次操作，他可以选择两个不同的下标 i,j，要求 a 
i
​
 ≥2。设操作前 a 
i
​
 =x，将 a 
i
​
  改为 x−1，将 a 
j
​
  改为 x−2，其余元素保持不变。

小苯可以进行任意次操作，也可以不操作。你的任务就是求出，数组中的最小值最大可以达到多少。

输入格式
每个测试文件均包含多组测试数据。第一行输入一个整数 T（1≤T≤10 
4
 ），代表数据组数。每组测试数据描述如下：

第一行输入一个整数 n（1≤n≤2×10 
5
 ），表示数组长度。

第二行输入 n 个整数 a 
1
​
 ,a 
2
​
 ,…,a 
n
​
 （0≤a 
i
​
 ≤10 
9
 ），表示数组的元素。

保证所有测试数据的 n 之和不超过 2×10 
5
 。

输出格式
对于每组测试数据，输出一个整数，表示数组最小值能够达到的最大值。

输入输出样例
输入 #1复制

2
5
0 0 6 1 2
5
7 1 1 1 1
输出 #1复制

2
3
说明/提示
【样例解释】

第一组测试数据，可以依次选择下标对 (3,1),(3,2),(3,4)，得到 (0,0,6,1,2)→(4,0,5,1,2)→(4,3,4,1,2)→(4,3,3,2,2)，最小值达到 2。

第二组测试数据，可以将数组变成 (4,4,4,3,3)，最小值达到 3。可以证明，这两组数据都无法得到更大的最小值。

【数据范围】

对于 30% 的测试数据，n≤6，a 
i
​
 ≤6，且单个测试文件中所有测试数据的 n 之和不超过 100。

对于 100% 的测试数据，1≤T≤10 
4
 ，1≤n≤2×10 
5
 ，0≤a 
i
​
 ≤10 
9
 ，且单个测试文件中所有测试数据的 n 之和不超过 2×10 
5
 。 """
#7 1 1 1 1
#6 5 1 1 1
#5 5 4 1 1
#5 4 4 3 1
#4 4 4 3 3
import sys
from heapq import heappop,heappush,heapify
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
t = int(input())
for _ in range(t):
    n = int(input())
    arr = list(read())
    large_arr = [-number for number in arr]
    #创建大顶堆小顶堆
    heapify(arr)
    heapify(large_arr)
    small_heap = arr
    large_heap = large_arr
    del arr
    del large_arr
    while(True):
        small = heappop(small_heap)
        large = -heappop(large_heap)
        number1 = large-1
        number2 = large-2
        if(number2 < small):
            print(small)
            break
        heappush(small_heap,number2)
        heappush(small_heap,number1)
        heappush(large_heap,-number2)
        heappush(large_heap,-number1)

