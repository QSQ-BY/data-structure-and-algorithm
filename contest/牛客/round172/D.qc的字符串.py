""" 链接：https://ac.nowcoder.com/acm/contest/144191/D
来源：牛客网

题目描述 
给定一个仅包含小写字母的字符串 
𝑠
s，你需要将整个字符串切成若干个非空连续段，对于每一段，其中出现过的每一种字母都至少出现两次。
请计算你最多能将 
𝑠
s 切成多少段；若无合法分法，请输出 
−
1
−1。
输入描述:
第一行输入一个整数 
𝑛
(
1
≤
𝑛
≤
5000
)
n(1≤n≤5000)，表示字符串的长度。
第二行输入一个长度为 
𝑛
n、仅包含小写字母的字符串 
𝑠
s。
输出描述:
若无解，请输出 
−
1
−1；否则，请参考下方格式输出：
∙
 
∙输出一个整数，表示最多能切成的段数。
示例1
输入
复制
6
aabbaa
输出
复制
3
说明
可以切成 
aa
,
bb
,
aa
aa,bb,aa 三段。每段至少有两个字符，因此无法切成更多段。
示例2
输入
复制
6
aabbab
输出
复制
1
示例3
输入
复制
5
aabcc
输出
复制
-1 """
import sys
input = sys.stdin.buffer.readline

n = int(input())
string = input().decode().strip()
a = [ord(ch) - ord('a') for ch in string]

#dp[i]表示对于前i个字符进行划分最大能划分出多少段
dp = [-1] * (n + 1)
dp[0] = 0
for r in range(n):
    cnt = [0] * 26
    single = 0

    # 逐渐向左扩展最后一段 a[l:r+1]
    for l in range(r, -1, -1):
        ch = a[l]
        cnt[ch] += 1

        if cnt[ch] == 1:
            single += 1
        elif cnt[ch] == 2:
            single -= 1
        if single == 0 and dp[l] != -1:
            dp[r + 1] = max(dp[r + 1], dp[l] + 1)
print(dp[n])
