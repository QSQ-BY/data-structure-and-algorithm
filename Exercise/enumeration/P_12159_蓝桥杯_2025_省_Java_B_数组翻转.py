""" 题目描述
小明生成了一个长度为 n 的正整数数组 a 
1
​
 ,a 
2
​
 ,…,a 
n
​
 ，他可以选择连续的一段数 a 
l
​
 ,a 
l+1
​
 ,…,a 
r
​
 ，如果其中所有数都相等即 a 
l
​
 =a 
l+1
​
 =⋯=a 
r
​
 ，那么他可以获得 (r−l+1)×a 
l
​
  的分数。

在选择之前，为了让分数尽可能大，他决定先选择数组中的一段区间，对其进行左右翻转。他想知道在对数组进行翻转之后他能获得的最大分数是多少？

提示：当翻转 a 
l
​
  到 a 
r
​
  这段区间后，整个数组会变为：

a 
1
​
 ,a 
2
​
 ,…,a 
l−1
​
 ,a 
r
​
 ,a 
r−1
​
 ,…,a 
l+1
​
 ,a 
l
​
 ,a 
r+1
​
 ,…,a 
n
​
 
输入格式
输入共两行。

第一行为一个正整数 n。
第二行为 n 个由空格分开的正整数 a 
1
​
 ,a 
2
​
 ,…,a 
n
​
 。
输出格式
输出共 1 行，一个整数表示答案。

输入输出样例
输入 #1复制

7
4 4 3 3 2 1 3
输出 #1复制

9
说明/提示
样例说明
翻转区间 [5,7]，数组变为 4,4,3,3,3,1,2，最大分数为选择三个 3。

评测用例规模与约定
对于 20% 的评测用例，n≤500。
对于 100% 的评测用例，1≤n≤10 
6
 ，1≤a 
i
​
 ≤10 
6
 。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n = int(input())
arr = list(read())
intervals = {}
#intervals[number]表示连续个number的连续子序列的第一第二大长度
cur_number = arr[0]
length = 1
for i in range(1,n):
    number = arr[i]
    if(number == cur_number):
        length += 1
    else:
        if(cur_number not in intervals):
            intervals[cur_number] = [length]
        elif(cur_number in intervals and len(intervals[cur_number]) == 1):
            intervals[cur_number].append(length)
        elif(cur_number in intervals and len(intervals[cur_number]) == 2):
            for i,best in enumerate(intervals[cur_number]):
                if(best < length):
                    intervals[cur_number][i] = length
                    break
        length = 1
        cur_number = number

if(cur_number not in intervals):
    intervals[cur_number] = [length]
elif(cur_number in intervals and len(intervals[cur_number]) == 1):
    intervals[cur_number].append(length)
elif(cur_number in intervals and len(intervals[cur_number]) == 2):
    for i,best in enumerate(intervals[cur_number]):
        if(best < length):
            intervals[cur_number][i] = length
            break

ans = 0
for number,best in intervals.items():
    if(len(best) == 1):
        ans = max(ans,number*best[0])
    else:
        ans = max(ans,number * (best[0] + best[1]))
print(ans)