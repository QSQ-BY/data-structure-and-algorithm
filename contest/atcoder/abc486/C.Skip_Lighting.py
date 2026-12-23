""" Problem Statement  问题陈述
There are 
N lamps arranged in a row from left to right, all of which are initially off.
从左到右共有 
N 盏灯排成一排，起初它们都是熄灭的。

You are given an integer 
K. You may perform the following operation any number of times.
你有一个整数 
K 。你可以任意多次执行以下操作。

Choose one lamp, then repeat the following any number of times: choose the lamp 
K positions to the right of the previously chosen lamp. Turn on all the chosen lamps at once.
选择一盏灯，然后重复以下操作任意多次：选择位于之前所选灯光右侧 
K 位置的灯，将所有被选中的灯同时点亮。
You may turn on a lamp that is already on.
你可以打开已经亮着的灯。

You are given a string 
S of length 
N. Find the minimum number of operations required to reach the state where the 
i-th lamp from the left is on if 
S 
i
​
  is o, and off if 
S 
i
​
  is ..
给定一个长度为 
N 的字符串 
S 。请找出所需的最少操作次数，使得当 
S 
i
​
  等于 o 时，从左数第 
i 盏灯处于亮态；而当 
S 
i
​
  等于 . 时，该灯处于灭态。

Constraints  约束条件
1≤K<N≤3×10 
5
 
N and 
K are integers.
N 和 
K 是整数。
S is a string of length 
N consisting of o and ..
S 是一个长度为 
N 的字符串，由 o 和 . 组成。
Input  输入
The input is given from Standard Input in the following format:
输入数据从标准输入以如下格式给出：

N 
K
S
Output  输出
Print the answer.  打印答案。

Sample Input 1  示例输入 1 复制
Copy  复制
11 2
o.o...o.o.o
Sample Output 1  示例输出 1 复制
Copy  复制
2
The target state can be reached by the following 
2 operations.
可以通过以下 
2 操作达到目标状态。

Turn on the 
1-st and 
3-rd lamps from the left.
打开从左数第 
1 盏和第 
3 盏灯。
Turn on the 
7-th, 
9-th, and 
11-th lamps from the left.
打开从左数第 
7 盏、第 
9 盏和第 
11 盏灯。
On the other hand, the target state cannot be reached by 
1 operation or less. For instance, if you perform just one operation of turning on the 
1-st, 
3-rd, 
5-th, 
7-th, 
9-th, and 
11-th lamps from the left, the 
5-th lamp from the left is not off in the resulting state.
另一方面，仅通过 
1 次操作或更少的操作是无法达到目标状态的。例如，如果只进行一次操作，即打开从左数第 
1 、第 
3 、第 
5 、第 
7 、第 
9 和第 
11 盏灯，那么最终状态下，从左数第 
5 盏灯仍然不会熄灭。

Hence, print 
2.  因此，打印 
2 。

Sample Input 2  示例输入 2 复制
Copy  复制
8 3
ooo.oooo
Sample Output 2  示例输出 2 复制
Copy  复制
4
The target state can be reached by the following 
4 operations.
可以通过以下 
4 操作达到目标状态。

Turn on the 
1-st lamp from the left.
打开最左边的第 
1 盏灯。
Turn on the 
3-rd and 
6-th lamps from the left.
打开从左数第 
3 盏和第 
6 盏灯。
Turn on the 
2-nd, 
5-th, and 
8-th lamps from the left.
打开从左数第 
2 盏、第 
5 盏和第 
8 盏灯。
Turn on the 
7-th lamp from the left.
打开从左数第 
7 盏灯。
Sample Input 3  示例输入 3 复制
Copy  复制
40 5
.oooo.o..o...oo.oo..o.oo.oo..o..o..o.oo.
Sample Output 3  示例输出 3 复制
Copy  复制
14 """

import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n,m = read()
#o表示打开, .表示熄灭
target = list(input().decode().strip())
state = [0]*n
ans = 0
for i in range(n):
    #如果已经打开了或者本来就不需要打开直接继续循环
    if(state[i] == 1):
        continue
    if(target[i] == "."):
        continue
    ans += 1
    j = i
    while(j<n and target[j] == "o" and state[j] == 0):
        state[j] = 1
        j += m

print(ans)

