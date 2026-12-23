""" 题目描述
给定一个数组 [p[1],p[2],…,p[n]]，其中所有数互不相同，且均为 1 到 n 之间的正整数。你只能对数组执行以下操作：选择两个下标 x 和 y，使得 ∣p[x]−p[y]∣=1，然后交换 p[x] 和 p[y] 的值。我们希望将这个数组按升序排序，即对于所有 i∈{1,2,…,n}，使 p[i]=i。例如，我们可以通过两次操作将数组 [p[1]=2,p[2]=3,p[3]=1] 排序：

交换 p[1] 和 p[3]。数组变为 [p[1]=1,p[2]=3,p[3]=2]。
交换 p[2] 和 p[3]。数组变为 [p[1]=1,p[2]=2,p[3]=3]，此时数组已按升序排序。
请编写一个程序，计算将给定数组按升序排序所需的最少操作次数。

输入格式
输入包含两行。第一行包含一个整数 n。第二行包含 n 个空格分隔的数 p[1],p[2],…,p[n]，表示数组 [p[1],p[2],…,p[n]]。

输出格式
输出一个整数，表示将给定数组排序所需的最少操作次数。

输入输出样例
输入 #1复制

3
1 3 2
输出 #1复制

1
输入 #2复制

5
5 3 2 1 4
输出 #2复制

7
说明/提示
1<n≤200000
1≤p[i]≤n
所有 p[i] 互不相同。
翻译由 DeepSeek V3.2 完成 """

import sys
input = sys.stdin.buffer.readline

def read():
    return map(int,input().split())

#count函数用于计算整个数组的逆序对个数
def count(arr:list)->int:
    n = len(arr)
    if(n == 0 or n== 1):
        return 0
    if(n == 2):
        if(arr[0] < arr[1]):
            return 0
        else:
            return 1
    mid = n//2
    arr1 = arr[:mid]
    arr2 = arr[mid:]
    ret = count(arr1) + count(arr2)
    arr1.sort()
    arr2.sort()
    index1 = index2 = 0
    add = 0
    while(index1 < len(arr1) or index2 < len(arr2)):
        if(index2 == len(arr2) or (index1 < len(arr1) and index2 < len(arr2) and arr1[index1] < arr2[index2])):
            index1 += 1
            #此时把序列1进行归并
        else:
            index2 += 1
            add += len(arr1) - index1
    ret += add
    return ret

n = int(input())
arr = list(read())
print(count(arr))
