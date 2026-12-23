""" Score : 
200 points  得分： 
200 分

Problem Statement  问题陈述
A sports match is being played.
正在举行一场体育比赛。

At the start of the match, 
N players are on the field, and their uniform numbers are 
A 
1
​
 ,…,A 
N
​
 .
比赛开始时，有 
N 名球员在场上，他们的球衣号码是 
A 
1
​
 ,…,A 
N
​
  。

Between the start and the end of the match, 
M substitutions were made. In the 
i-th substitution, the player with uniform number 
X 
i
​
  on the field was replaced by the player with uniform number 
Y 
i
​
  on the bench.
从比赛开始到结束，共进行了 
M 次换人。在第 
i 次换人时，场上身穿号码为 
X 
i
​
  的球员被替补下场，由替补席上身穿号码为 
Y 
i
​
  的球员上场。

Find the uniform numbers of the players on the field at the end of the match.
找出比赛结束时场上的球员人数。

Constraints  约束条件
1≤N≤100
1≤A 
i
​
 ≤100
The 
A 
i
​
  are pairwise distinct.
A 
i
​
  两两互不相同。
1≤M≤100
1≤X 
i
​
 ,Y 
i
​
 ≤100
At the time of the 
i-th substitution, the player with uniform number 
X 
i
​
  is on the field, and the player with uniform number 
Y 
i
​
  is not on the field.
在第 
i 次换人时，身穿 
X 
i
​
  号球衣的球员在场上，而身穿 
Y 
i
​
  号球衣的球员不在场上。
All input values are integers.
所有输入值均为整数。
Input  输入
The input is given from Standard Input in the following format:
输入数据从标准输入以如下格式给出：

N 
M
A 
1
​
  
… 
A 
N
​
 
X 
1
​
  
Y 
1
​
 
⋮
X 
M
​
  
Y 
M
​
 
Output  输出
Print the uniform numbers of the players on the field at the end of the match in ascending order, separated by spaces.
比赛结束后，按升序打印场上球员的统一编号，编号之间用空格分隔。

Sample Input 1  示例输入 1 复制
Copy  复制
3 3
3 1 4
3 2
2 5
1 8
Sample Output 1  示例输出 1 复制
Copy  复制
4 5 8
At the start of the match, the uniform numbers of the players on the field are 
1,3,4.
比赛开始时，场上球员的统一号码为 
1,3,4 。
After the 
1-st substitution, the uniform numbers of the players on the field are 
1,2,4.
经过第 
1 次替换后，场上的球员人数为 
1,2,4 人。
After the 
2-nd substitution, the uniform numbers of the players on the field are 
1,4,5.
经过第 
2 次替换后，场上的球员人数为 
1,4,5 人。
After the 
3-rd substitution, the uniform numbers of the players on the field are 
4,5,8.
经过第 
3 次替换后，场上的球员人数为 
4,5,8 人。
Sample Input 2  示例输入 2 复制
Copy  复制
1 4
1
1 2
2 1
1 2
2 1
Sample Output 2  示例输出 2 复制
Copy  复制
1
A player with the same uniform number may enter the field again.
身穿相同球衣号码的球员可以再次上场。 """
import sys
input = sys.stdin.buffer.readline
def read():
    return map(int,input().split())

n,m = read()
arr = set(read())
for _ in range(m):
    a,b = read()
    arr.remove(a)
    arr.add(b)

arr = list(arr)
arr.sort()
print(*arr)