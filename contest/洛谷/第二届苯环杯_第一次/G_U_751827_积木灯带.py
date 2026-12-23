""" 题目描述
小苯有 n 块长方形积木，按照 1,2,…,n 编号。第 i 块积木的两条相邻边长分别为 h 
i
​
 ,w 
i
​
 。

小苯可以自行决定这些积木的左右顺序，将它们从左到右拼成一排。摆放前，每块积木都可以旋转任意次，每次旋转 90 
∘
 。

所有积木都放在水平地面的上方，每块积木的整个底边都与地面接触。相邻两块积木之间没有空隙，积木内部不能重叠。

摆放完成后，小苯要沿着拼接图形裸露在外的边缘安装灯带。与地面接触的底边不安装灯带，两块积木相互接触的部分也不安装灯带，其余边缘均需要安装。

你的任务就是求出，通过安排积木的左右顺序并选择每块积木的朝向，安装灯带所需的最小总长度。

样例3的一种最优方案

输入格式
每个测试文件均包含多组测试数据。第一行输入一个整数 T（1≤T≤10 
4
 ），表示测试数据的组数。每组测试数据描述如下：

第一行输入一个整数 n（1≤n≤2×10 
5
 ），表示积木的数量。

接下来 n 行，每行输入两个整数 h 
i
​
 ,w 
i
​
 （1≤h 
i
​
 ,w 
i
​
 ≤10 
9
 ），表示第 i 块积木的两条相邻边长。

单个输入文件中，所有测试数据的 n 之和不超过 2×10 
5
 。

输出格式
对于每组测试数据，输出一行一个整数，表示所需灯带的最小总长度。

输入输出样例
输入 #1复制

3
1
2 3
3
1 2
1 2
1 2
4
1 1
3 3
1 1
3 3
输出 #1复制

7
7
14
说明/提示
【样例解释】

第一组数据中，让积木的高度为 2、底边长为 3。顶部需要长度为 3 的灯带，左右两侧各需要长度为 2 的灯带，总长度为 7。

第二组数据中，让三块积木的高度均为 2、底边长均为 1。拼成的图形是一个高为 2、底边长为 3 的长方形，所需灯带总长度为 3+2+2=7。

第三组数据的解释见题面中的图。

可以证明，以上摆放分别达到了各组数据的最小值。

【数据范围】

对于 30% 的测试数据，满足 T≤10，n≤18，且单个输入文件中所有测试数据的 n 之和不超过 100。

对于另外 30% 的测试数据，满足所有 h 
i
​
 =w 
i
​
 。

对于所有测试数据，满足：

1≤T≤10 
4
 ；

1≤n≤2×10 
5
 ；

1≤h 
i
​
 ,w 
i
​
 ≤10 
9
 ；

单个输入文件中所有测试数据的 n 之和不超过 2×10 
5
 。 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

t = int(input())
def wrong_solution(n,arr):
    #dp[i][0]表示考虑前i个积木，且最后一个积木不旋转的情况下
    #所能获得的最短的灯带
    #dp[i][1]则是把最后一个积木旋转90度的情况下
    dp = [[float("inf")]*2 for _ in range(n)]
    dp[0][0] = 2*arr[0][0] + arr[0][1]
    dp[0][1] = 2*arr[0][1] + arr[0][0]
    for i in range(1,n):
        h,w = arr[i][0],arr[i][1]
        pre_h,pre_w = arr[i-1][0],arr[i-1][1]
        dp[i][0] = min(dp[i][0],dp[i-1][0] + w+2*max(0,h - pre_h),dp[i-1][1] + w + 2*max(0,(h - pre_w)))
        dp[i][1] = min(dp[i][1],dp[i-1][0] + h+2*max(0,w - pre_h),dp[i-1][1] + h + 2*max(0,(w - pre_w)))
    return min(dp[n-1][0],dp[n-1][1])

def solution(n, arr):
    blocks = []
    min_height = 0
    total_width = 0
    for h, w in arr:
        short_side = min(h, w)
        long_side = max(h, w)
        blocks.append((long_side, short_side))
        min_height = max(min_height, short_side)

        # 暂时都让短边作高度、长边作宽度
        total_width += long_side

    blocks.sort()
    i = 0
    # 在初始高度上限下，能旋转的积木全部旋转
    while i < n and blocks[i][0] <= min_height:
        long_side, short_side = blocks[i]
        total_width -= long_side - short_side
        i += 1
    ans = total_width + 2 * min_height

    # 依次把高度上限提高到下一个长边长度
    while i < n:
        height = blocks[i][0]

        # 同一高度下，新允许旋转的积木一起处理
        while i < n and blocks[i][0] == height:
            long_side, short_side = blocks[i]
            total_width -= long_side - short_side
            i += 1

        ans = min(ans, total_width + 2 * height)
    return ans

for _ in range(t):
    n = int(input())
    arr = []
    for _ in range(n):
        h,w = read()
        arr.append((h,w))
    #arr.sort(key = lambda x:x[0] + x[1])
    #ans = wrong_solution(n,arr)
    #arr.sort(key = lambda x:min(x[0],x[1]))
    #ans = min(ans,wrong_solution(n,arr))
    #arr.sort(key = lambda x:max(x[0],x[1]))
    #ans = min(ans,wrong_solution(n,arr))
    #arr.sort(key = lambda x:abs(x[0] - x[1]))
    #ans = min(ans,wrong_solution(n,arr))
    ans = solution(n,arr)
    print(ans)

