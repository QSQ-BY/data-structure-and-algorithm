""" Problem Statement  问题陈述
You are given a string 
S of length 
N consisting of A, B, and C.
你将得到一个长度为 
N 的字符串 
S ，该字符串由 A 、 B 和 C 组成。

We split 
S at two positions to divide it into three non-empty substrings. Formally, let 
S 
k
​
  denote the 
k-th character of 
S; we choose a pair of integers 
(i,j) such that 
1≤i<j<N, and divide 
S into three substrings 
S 
1
​
 S 
2
​
 …S 
i
​
 , 
S 
i+1
​
 S 
i+2
​
 …S 
j
​
 , and 
S 
j+1
​
 S 
j+2
​
 …S 
N
​
 .
我们将 
S 在两个位置处分割，从而得到三个非空的子串。具体来说，用 
S 
k
​
  表示 
S 中的第 
k 个字符；我们选择一对整数 
(i,j) ，使得 
1≤i<j<N 成立，进而将 
S 分割成 
S 
1
​
 S 
2
​
 …S 
i
​
  、 
S 
i+1
​
 S 
i+2
​
 …S 
j
​
  和 
S 
j+1
​
 S 
j+2
​
 …S 
N
​
  这三个子串。

Find the number of ways to split 
S such that each of the three substrings contains all of A, B, and C.
求出将 
S 分割成若干部分的方法数，使得这三个子串各自都包含 A 、 B 和 C 。

Constraints  约束条件
3≤N≤3×10 
5
 
N is an integer.   
N 是一个整数。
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
Print the answer.  打印答案。

Sample Input 1  示例输入 1 复制
Copy  复制
12
AABCCABCCBCA
Sample Output 1  示例输出 1 复制
Copy  复制
5
Using | to denote the positions where the string is split, there are five ways to split it: AABC|CAB|CCBCA, AABC|CABC|CBCA, AABC|CABCC|BCA, AABCC|ABC|CBCA, and AABCC|ABCC|BCA.
用 | 表示字符串被分割的位置，共有五种分割方式： AABC|CAB|CCBCA 、 AABC|CABC|CBCA 、 AABC|CABCC|BCA 、 AABCC|ABC|CBCA 和 AABCC|ABCC|BCA 。

Sample Input 2  示例输入 2 复制
Copy  复制
3
ABC
Sample Output 2  示例输出 2 复制
Copy  复制
0
Sample Input 3  示例输入 3 复制
Copy  复制
20
BCACABCACACABCAACBCA
Sample Output 3  示例输出 3 复制
Copy  复制
65 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())
n = int(input())
string = input().decode().strip()
head = 0
tail = n-1
#head 和 tail分别表示最小的头分割位置和最大的尾分割位置
A = False
B = False
C = False
while(head <n and (A == False or B == False or C == False)):
    if(string[head] == "A"):
        A = True
    elif(string[head] == "B"):
        B = True
    else:
        C = True
    head += 1

A = False
B = False
C = False
while(tail >= 0 and (A == False or B == False or C == False)):
    if(string[tail] == "A"):
        A = True
    elif(string[tail] == "B"):
        B = True
    else:
        C = True
    tail -= 1
#现在只需要保证在[head,tail]闭区间内的一段满足同时出现ABC
if(tail - head+1 < 3):
    print(0)
    sys.exit()
s = set()
for i in range(head,tail+1):
    s.add(string[i])
if(len(s) <= 2):
    print(0)
    sys.exit()

INF = n + 1
nxt = [[INF]*3 for _ in range(n+2)]
for i in range(n-1, -1, -1):
    nxt[i] = nxt[i+1][:]
    nxt[i]["ABC".index(string[i])] = i
ans = 0
for i in range(head, tail + 1):
    f = max(nxt[i])
    if f <= tail+1:
        ans += tail - max(nxt[i]) + 1
print(ans)
