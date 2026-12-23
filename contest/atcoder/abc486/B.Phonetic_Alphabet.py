""" A - Phonetic Alphabet
A – 音标字母表 / 
Time Limit: 2 sec / Memory Limit: 1024 MiB
时间限制：2 秒 / 内存限制：1024 MiB

×
Until 2026-11-28(Sat) 21:40, posting problem content, impressions, or solution approaches on social media is prohibited by the rules.
在规则禁止之前，不得在社交媒体上发布问题内容、见解或解决方案。

×
AtCoder Rules against Generative AI - Version 20261014
AtCoder 针对生成式 AI 的规则——20261014 版本

It is prohibited to use generative AI in ongoing AtCoder contests. For details, please see this post.
在正在进行的 AtCoder 比赛中禁止使用生成式人工智能。详情请参阅此帖子。

This rule also applies for Unrated participants.
此规则也适用于未评级参赛者。


Score : 
100 points  得分： 
100 分

Problem Statement  问题陈述
You are given a string 
S of length 
N consisting of A, B, and C.
你将得到一个长度为 
N 的字符串 
S ，该字符串由 A 、 B 和 C 组成。

Define the string 
T 
i
​
  as Alpha if the 
i-th character of 
S is A, Bravo if it is B, and Charlie if it is C.
如果 
S 的第 
i 个字符是 A ，则将字符串 
T 
i
​
  定义为 Alpha ；如果是 B ，则定义为 Bravo ；如果是 C ，则定义为 Charlie 。

Print 
T 
1
​
 ,…,T 
N
​
  in order.  按顺序打印 
T 
1
​
 ,…,T 
N
​
  。

Constraints  约束条件
N is an integer between 
1 and 
100, inclusive.
N 是介于 
1 和 
100 之间的整数，包括两端值。
S is a string of length 
N consisting of A, B, and C.
S 是一个长度为 
N 的字符串，由 A 、 B 和 C 组成。
Input  输入
The input is given from Standard Input in the following format:
输入数据从标准输入以如下格式给出：

N
S
Output  输出
Print 
T 
1
​
 ,…,T 
N
​
  in this order, separated by spaces.
按此顺序打印 
T 
1
​
 ,…,T 
N
​
  ，用空格分隔。

Sample Input 1  示例输入 1 复制
Copy  复制
3
ABC
Sample Output 1  示例输出 1 复制
Copy  复制
Alpha Bravo Charlie
The 
1-st, 
2-nd, and 
3-rd characters of 
S are A, B, and C, respectively, so 
T 
1
​
 ,T 
2
​
 ,T 
3
​
  are Alpha, Bravo, and Charlie, respectively.
S 中的第 
1 个、第 
2 个和第 
3 个字符分别是 A 、 B 和 C ，因此 
T 
1
​
 ,T 
2
​
 ,T 
3
​
  分别对应 Alpha 、 Bravo 和 Charlie 。

Print these in this order.
按此顺序打印这些。

Sample Input 2  示例输入 2 复制
Copy  复制
6
CCABAC
Sample Output 2  示例输出 2 复制
Copy  复制
Charlie Charlie Alpha Bravo Alpha Charlie """
import sys
input = sys.stdin.buffer.readline
n = int(input())
string = input().decode().strip()
ans = []
for i,ch in enumerate(string):
    if(ch == "A"):
        ans.append("Alpha")
    elif(ch == "B"):
        ans.append("Bravo")
    elif(ch == "C"):
        ans.append("Charlie")

print(*ans)