""" 链接：https://ac.nowcoder.com/acm/contest/145137/B
来源：牛客网

题目描述 
小红有三堆石子，数量用数组 
𝑎
1
,
𝑎
2
,
𝑎
3
a 
1
​
 ,a 
2
​
 ,a 
3
​
  表示，其中 
𝑎
𝑖
a 
i
​
  表示第 
𝑖
i 堆的石子数量。
小红希望三堆石子数量相同，为此她可以进行若干次操作（可以不操作）。小红每次只能选择并执行以下两种操作中的一种：
∙
 
∙从一堆非空的石子中取出一颗，放入另一堆；
∙
 
∙直接在任意一堆中放入一颗石子。

请你计算使三堆石子数量相同最少需要多少次操作。
输入描述:
第一行输入三个整数 
𝑎
1
,
𝑎
2
,
𝑎
3
(
0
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
 ,a 
3
​
 (0≤a 
i
​
 ≤10 
9
 )，表示三堆石子的数量。
输出描述:
输出一个整数，表示最少操作次数。
示例1
输入
复制
1 2 6
输出
复制
3
说明
从第三堆向第一堆移动两颗、向第二堆移动一颗，即可使三堆均为 
3
3 颗。第一堆至少需要获得两颗、第二堆至少需要获得一颗，因此最少需要 
3
3 次操作。
示例2
输入
复制
0 0 4
输出
复制
4
示例3
输入
复制
5 5 5
输出
复制
0 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
a,b,c = read()
if((a + b + c)%3 == 0):
    target = (a+b+c)//3
    print((abs(target -a) + abs(target - b) + abs(target - c))//2)
else:
    ans = 1
    while((a + b + c + ans)%3 != 0):
        ans += 1
    target = (a+b+c+ans)//3
    print((abs(target - a) + abs(target - b) + abs(target - c) + ans) // 2)

