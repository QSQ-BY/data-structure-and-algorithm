""" 链接：https://ac.nowcoder.com/acm/contest/144649/A
来源：牛客网

题目描述 
小花有 
𝑛
n 颗糖果，你需要将它们装入编号为 
1
,
2
,
3
,
…
1,2,3,… 的礼盒。奇数编号的礼盒最多装 
𝑘
k 颗糖果，偶数编号的礼盒最多装 
𝑘
+
1
k+1 颗糖果。
礼盒必须从 
1
1 号开始按编号顺序使用，不能跳过礼盒。除最后一个使用的礼盒外，其余使用的礼盒都必须装满。

请你计算装下全部糖果最少需要使用多少个礼盒。
输入描述:
第一行输入两个整数 
𝑛
,
𝑘
(
1
≤
𝑛
,
𝑘
≤
2
×
1
0
5
)
n,k(1≤n,k≤2×10 
5
 )，表示糖果数量、礼盒容量参数。
输出描述:
输出一个整数，表示礼盒的最小使用数量。
示例1
输入
复制
2 3
输出
复制
1
示例2
输入
复制
6 2
输出
复制
3 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
n,k = read()
ans = 1
s = k
index = 1
while s<n:
    index += 1
    if(index%2 == 0):
        s += k+1
    else:
        s += k
    ans += 1

print(ans)