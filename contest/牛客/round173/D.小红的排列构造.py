""" 链接：https://ac.nowcoder.com/acm/contest/145137/D
来源：牛客网

题目描述 
小红有一个数组 
𝑎
1
,
𝑎
2
,
…
,
𝑎
𝑛
a 
1
​
 ,a 
2
​
 ,…,a 
n
​
 ，以及一个长度为 
𝑛
n 的排列 
𝑝
1
,
𝑝
2
,
…
,
𝑝
𝑛
p 
1
​
 ,p 
2
​
 ,…,p 
n
​
 。排列中的部分元素不可见，用 
−
1
−1 表示。
请将所有 
−
1
−1 替换为整数，还原出一个排列，使得对于任意 
1
≤
𝑖
,
𝑗
≤
𝑛
1≤i,j≤n，只要 
𝑝
𝑖
<
𝑝
𝑗
p 
i
​
 <p 
j
​
 ，就有 
𝑎
𝑖
≤
𝑎
𝑗
a 
i
​
 ≤a 
j
​
 。若不存在满足要求的排列，请输出 
−
1
−1。

【名词解释】
长度为 
𝑛
n 的排列：由 
1
,
2
,
…
,
𝑛
1,2,…,n 这 
𝑛
n 个整数、按任意顺序组成的数组（每个整数均恰好出现一次）。例如，
{
2
,
3
,
1
,
5
,
4
}
{2,3,1,5,4} 是一个长度为 
5
5 的排列，而 
{
1
,
2
,
2
}
{1,2,2} 和 
{
1
,
3
,
4
}
{1,3,4} 都不是排列，因为前者存在重复元素，后者包含了超出范围的数。
输入描述:
第一行输入一个整数 
𝑛
(
1
≤
𝑛
≤
2
×
1
0
5
)
n(1≤n≤2×10 
5
 )，表示数组长度。
第二行输入 
𝑛
n 个整数 
𝑎
1
,
𝑎
2
,
…
,
𝑎
𝑛
(
1
≤
𝑎
𝑖
≤
1
0
9
)
a 
1
​
 ,a 
2
​
 ,…,a 
n
​
 (1≤a 
i
​
 ≤10 
9
 )。
第三行输入 
𝑛
n 个整数 
𝑝
1
,
𝑝
2
,
…
,
𝑝
𝑛
p 
1
​
 ,p 
2
​
 ,…,p 
n
​
 ，其中 
𝑝
𝑖
=
−
1
p 
i
​
 =−1 或 
1
≤
𝑝
𝑖
≤
𝑛
1≤p 
i
​
 ≤n。保证不等于 
−
1
−1 的 
𝑝
𝑖
p 
i
​
  互不相同。
输出描述:
若无解，请输出 
−
1
−1；否则，请参考下方格式输出：
∙
 
∙输出 
𝑛
n 个整数，表示还原后的排列 
𝑝
1
,
𝑝
2
,
…
,
𝑝
𝑛
p 
1
​
 ,p 
2
​
 ,…,p 
n
​
 。

如果存在多个解决方案，您可以输出任意一个，系统会自动判定是否正确。注意，自测运行功能可能因此返回错误结果，请自行检查答案正确性。
示例1
输入
复制
5
3 1 3 2 1
-1 2 4 -1 -1
输出
复制
5 2 4 3 1
示例2
输入
复制
3
1 2 3
2 -1 -1
输出
复制
-1
示例3
输入
复制
4
7 7 7 7
-1 -1 -1 -1
输出
复制
4 2 1 3
说明
所有 
𝑎
𝑖
a 
i
​
  相等，任意排列都满足要求。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
n = int(input())
a = list(read())
p = list(read())
arr = sorted(a)
# 排名为 number 的位置，其值必须等于排序后的第 number 个值
for i,number in enumerate(p):
    if number != -1 and arr[number-1] != a[i]:
        print(-1)
        sys.exit()

used = set(p)
remain = list(x for x in range(1,n+1) if x not in used)
cur = 0
index = list(range(n))
index.sort(key = lambda x : a[x])
for i in index:
    if p[i] == -1 and cur <= len(remain) - 1:
        p[i] = remain[cur]
        cur += 1
print(*p)
